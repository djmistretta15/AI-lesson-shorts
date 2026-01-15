"""
Video Assembly Service API

Flask application that receives video clips, audio, and subtitles,
then uses ffmpeg to assemble the final TikTok-ready video.
"""

import os
import uuid
import shutil
import logging
from pathlib import Path

from flask import Flask, request, jsonify, send_file
from dotenv import load_dotenv

from ffmpeg_utils import assemble_full_video, download_file

load_dotenv()

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
WORK_DIR = os.getenv('WORK_DIR', '/tmp/assembly')
OUTPUT_DIR = os.getenv('OUTPUT_DIR', '/tmp/output')
STORAGE_TYPE = os.getenv('STORAGE_TYPE', 'local')  # local, s3, gcs
S3_BUCKET = os.getenv('S3_BUCKET', '')
GCS_BUCKET = os.getenv('GCS_BUCKET', '')
BASE_URL = os.getenv('BASE_URL', 'http://localhost:5000')

# Ensure directories exist
os.makedirs(WORK_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def upload_to_storage(local_path: str, filename: str) -> str:
    """Upload file to configured storage and return URL."""

    if STORAGE_TYPE == 's3':
        import boto3
        s3 = boto3.client('s3')
        s3_key = f'videos/{filename}'
        s3.upload_file(local_path, S3_BUCKET, s3_key)
        return f'https://{S3_BUCKET}.s3.amazonaws.com/{s3_key}'

    elif STORAGE_TYPE == 'gcs':
        from google.cloud import storage
        client = storage.Client()
        bucket = client.bucket(GCS_BUCKET)
        blob = bucket.blob(f'videos/{filename}')
        blob.upload_from_filename(local_path)
        return f'https://storage.googleapis.com/{GCS_BUCKET}/videos/{filename}'

    else:
        # Local storage - copy to output dir
        output_path = os.path.join(OUTPUT_DIR, filename)
        shutil.copy(local_path, output_path)
        return f'{BASE_URL}/videos/{filename}'


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'service': 'assembly'})


@app.route('/assemble', methods=['POST'])
def assemble():
    """
    Assemble video from clips, audio, and subtitles.

    Expected JSON body:
    {
        "clips": [
            {"sceneId": 1, "url": "https://...clip1.mp4"},
            {"sceneId": 2, "url": "https://...clip2.mp4"}
        ],
        "audioUrl": "https://...narration.mp3",
        "subtitles": "WEBVTT\\n\\n00:00:00.000 --> 00:00:05.000\\nOnce upon a time...",
        "title": "The Bystander",
        "moral": "Speak up when you see wrong.",
        "outputFormat": {
            "width": 1080,
            "height": 1920,
            "fps": 30
        }
    }
    """
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No JSON body provided'}), 400

        clips = data.get('clips', [])
        audio_url = data.get('audioUrl')
        subtitles = data.get('subtitles', '')
        title = data.get('title', 'Untitled')
        moral = data.get('moral', '')
        output_format = data.get('outputFormat', {})

        if not clips:
            return jsonify({'error': 'No clips provided'}), 400

        if not audio_url:
            return jsonify({'error': 'No audio URL provided'}), 400

        # Generate unique job ID
        job_id = str(uuid.uuid4())[:8]
        job_work_dir = os.path.join(WORK_DIR, job_id)

        # Extract format parameters
        width = output_format.get('width', 1080)
        height = output_format.get('height', 1920)
        fps = output_format.get('fps', 30)

        # Generate output filename
        safe_title = ''.join(c if c.isalnum() or c in '-_' else '-' for c in title)
        output_filename = f'{safe_title}-{job_id}.mp4'
        local_output_path = os.path.join(job_work_dir, output_filename)

        logger.info(f'Starting assembly job {job_id}: {len(clips)} clips')

        # Run assembly pipeline
        video_info = assemble_full_video(
            clips=clips,
            audio_url=audio_url,
            subtitles=subtitles,
            output_path=local_output_path,
            work_dir=job_work_dir,
            width=width,
            height=height,
            fps=fps
        )

        # Upload to storage
        video_url = upload_to_storage(local_output_path, output_filename)

        # Cleanup work directory
        shutil.rmtree(job_work_dir, ignore_errors=True)

        logger.info(f'Assembly job {job_id} completed: {video_url}')

        return jsonify({
            'success': True,
            'jobId': job_id,
            'videoUrl': video_url,
            'duration': video_info['duration'],
            'resolution': video_info['resolution'],
            'fileSize': video_info['file_size'],
            'title': title,
            'moral': moral
        })

    except Exception as e:
        logger.exception(f'Assembly failed: {str(e)}')
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/videos/<filename>', methods=['GET'])
def serve_video(filename):
    """Serve video files from local storage."""
    video_path = os.path.join(OUTPUT_DIR, filename)
    if os.path.exists(video_path):
        return send_file(video_path, mimetype='video/mp4')
    return jsonify({'error': 'Video not found'}), 404


@app.route('/probe', methods=['POST'])
def probe():
    """
    Probe a video URL and return metadata.

    Expected JSON body:
    {
        "url": "https://...video.mp4"
    }
    """
    try:
        data = request.get_json()
        url = data.get('url')

        if not url:
            return jsonify({'error': 'No URL provided'}), 400

        # Download to temp file
        job_id = str(uuid.uuid4())[:8]
        temp_path = os.path.join(WORK_DIR, f'probe-{job_id}.mp4')

        download_file(url, temp_path)

        from ffmpeg_utils import probe_video
        metadata = probe_video(temp_path)

        # Cleanup
        os.remove(temp_path)

        return jsonify({
            'success': True,
            'metadata': metadata
        })

    except Exception as e:
        logger.exception(f'Probe failed: {str(e)}')
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'false').lower() == 'true'

    app.run(host='0.0.0.0', port=port, debug=debug)
