"""
ffmpeg utilities for video assembly.
Handles clip concatenation, audio mixing, and subtitle burning.
"""

import subprocess
import os
import tempfile
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def download_file(url: str, dest_path: str) -> str:
    """Download a file from URL to local path."""
    import requests

    response = requests.get(url, stream=True, timeout=120)
    response.raise_for_status()

    with open(dest_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

    return dest_path


def create_concat_file(clip_paths: list[str], output_path: str) -> str:
    """Create a concat demuxer file for ffmpeg."""
    with open(output_path, 'w') as f:
        for clip_path in clip_paths:
            # Escape single quotes in paths
            escaped_path = clip_path.replace("'", "'\\''")
            f.write(f"file '{escaped_path}'\n")
    return output_path


def probe_video(video_path: str) -> dict:
    """Get video metadata using ffprobe."""
    cmd = [
        'ffprobe',
        '-v', 'quiet',
        '-print_format', 'json',
        '-show_format',
        '-show_streams',
        video_path
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    import json
    return json.loads(result.stdout)


def get_video_duration(video_path: str) -> float:
    """Get duration of a video file in seconds."""
    probe = probe_video(video_path)
    return float(probe['format']['duration'])


def concatenate_clips(
    clip_paths: list[str],
    output_path: str,
    target_width: int = 1080,
    target_height: int = 1920,
    target_fps: int = 30
) -> str:
    """
    Concatenate multiple video clips into one.
    Normalizes all clips to the same resolution, fps, and codec.
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        concat_file = f.name
        for clip_path in clip_paths:
            escaped = clip_path.replace("'", "'\\''")
            f.write(f"file '{escaped}'\n")

    try:
        # First pass: normalize all clips
        normalized_clips = []
        for i, clip_path in enumerate(clip_paths):
            normalized_path = clip_path.replace('.mp4', f'_normalized_{i}.mp4')

            normalize_cmd = [
                'ffmpeg', '-y',
                '-i', clip_path,
                '-vf', f'scale={target_width}:{target_height}:force_original_aspect_ratio=decrease,pad={target_width}:{target_height}:(ow-iw)/2:(oh-ih)/2,fps={target_fps}',
                '-c:v', 'libx264',
                '-preset', 'fast',
                '-crf', '23',
                '-c:a', 'aac',
                '-ar', '44100',
                '-ac', '2',
                normalized_path
            ]

            logger.info(f"Normalizing clip {i+1}/{len(clip_paths)}")
            subprocess.run(normalize_cmd, check=True, capture_output=True)
            normalized_clips.append(normalized_path)

        # Create new concat file with normalized clips
        with open(concat_file, 'w') as f:
            for clip_path in normalized_clips:
                escaped = clip_path.replace("'", "'\\''")
                f.write(f"file '{escaped}'\n")

        # Second pass: concatenate
        concat_cmd = [
            'ffmpeg', '-y',
            '-f', 'concat',
            '-safe', '0',
            '-i', concat_file,
            '-c', 'copy',
            output_path
        ]

        logger.info("Concatenating clips")
        subprocess.run(concat_cmd, check=True, capture_output=True)

        # Cleanup normalized clips
        for clip_path in normalized_clips:
            if os.path.exists(clip_path):
                os.remove(clip_path)

        return output_path

    finally:
        if os.path.exists(concat_file):
            os.remove(concat_file)


def mix_audio(
    video_path: str,
    audio_path: str,
    output_path: str,
    video_volume: float = 0.3,
    audio_volume: float = 1.0
) -> str:
    """
    Mix external audio track with video.
    Replaces or mixes with original video audio.
    """
    cmd = [
        'ffmpeg', '-y',
        '-i', video_path,
        '-i', audio_path,
        '-filter_complex', f'[0:a]volume={video_volume}[v];[1:a]volume={audio_volume}[a];[v][a]amix=inputs=2:duration=first[out]',
        '-map', '0:v',
        '-map', '[out]',
        '-c:v', 'copy',
        '-c:a', 'aac',
        '-ar', '44100',
        output_path
    ]

    logger.info("Mixing audio tracks")
    subprocess.run(cmd, check=True, capture_output=True)
    return output_path


def replace_audio(
    video_path: str,
    audio_path: str,
    output_path: str
) -> str:
    """Replace video audio entirely with external audio track."""
    cmd = [
        'ffmpeg', '-y',
        '-i', video_path,
        '-i', audio_path,
        '-map', '0:v',
        '-map', '1:a',
        '-c:v', 'copy',
        '-c:a', 'aac',
        '-ar', '44100',
        '-shortest',
        output_path
    ]

    logger.info("Replacing audio track")
    subprocess.run(cmd, check=True, capture_output=True)
    return output_path


def burn_subtitles(
    video_path: str,
    subtitle_content: str,
    output_path: str,
    font_size: int = 24,
    font_color: str = 'white',
    outline_color: str = 'black',
    outline_width: int = 2,
    margin_bottom: int = 100
) -> str:
    """
    Burn subtitles into video (hard-coded).
    Accepts WebVTT content as string.
    """
    # Write subtitle content to temp file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.vtt', delete=False, encoding='utf-8') as f:
        subtitle_file = f.name
        f.write(subtitle_content)

    try:
        # Convert colors to ffmpeg format
        primary_color = '&HFFFFFF' if font_color == 'white' else '&H000000'
        outline_color_hex = '&H000000' if outline_color == 'black' else '&HFFFFFF'

        style = f"FontSize={font_size},PrimaryColour={primary_color},OutlineColour={outline_color_hex},Outline={outline_width},Alignment=2,MarginV={margin_bottom}"

        cmd = [
            'ffmpeg', '-y',
            '-i', video_path,
            '-vf', f"subtitles={subtitle_file}:force_style='{style}'",
            '-c:v', 'libx264',
            '-preset', 'fast',
            '-crf', '23',
            '-c:a', 'copy',
            output_path
        ]

        logger.info("Burning subtitles into video")
        subprocess.run(cmd, check=True, capture_output=True)
        return output_path

    finally:
        if os.path.exists(subtitle_file):
            os.remove(subtitle_file)


def add_text_overlay(
    video_path: str,
    text: str,
    output_path: str,
    position: str = 'bottom',
    font_size: int = 36,
    font_color: str = 'white',
    start_time: float = 0,
    duration: float = None
) -> str:
    """
    Add text overlay to video (for moral statement at end).
    """
    # Calculate y position
    if position == 'bottom':
        y_expr = 'h-th-100'
    elif position == 'center':
        y_expr = '(h-th)/2'
    else:
        y_expr = '100'

    # Build drawtext filter
    drawtext = f"drawtext=text='{text}':fontsize={font_size}:fontcolor={font_color}:x=(w-tw)/2:y={y_expr}:borderw=2:bordercolor=black"

    if start_time > 0 or duration:
        enable_expr = f"enable='gte(t,{start_time})"
        if duration:
            enable_expr += f"*lt(t,{start_time + duration})"
        enable_expr += "'"
        drawtext += f":{enable_expr}"

    cmd = [
        'ffmpeg', '-y',
        '-i', video_path,
        '-vf', drawtext,
        '-c:v', 'libx264',
        '-preset', 'fast',
        '-crf', '23',
        '-c:a', 'copy',
        output_path
    ]

    logger.info("Adding text overlay")
    subprocess.run(cmd, check=True, capture_output=True)
    return output_path


def assemble_full_video(
    clips: list[dict],
    audio_url: str,
    subtitles: str,
    output_path: str,
    work_dir: str,
    width: int = 1080,
    height: int = 1920,
    fps: int = 30
) -> dict:
    """
    Full assembly pipeline:
    1. Download all clips
    2. Concatenate clips
    3. Replace/mix audio
    4. Burn subtitles
    5. Return final video info
    """
    os.makedirs(work_dir, exist_ok=True)

    # Step 1: Download clips
    logger.info(f"Downloading {len(clips)} clips")
    local_clips = []
    for i, clip in enumerate(sorted(clips, key=lambda x: x.get('sceneId', i))):
        clip_url = clip.get('url') or clip.get('clipUrl')
        local_path = os.path.join(work_dir, f'clip_{i:03d}.mp4')
        download_file(clip_url, local_path)
        local_clips.append(local_path)

    # Step 2: Download audio
    logger.info("Downloading audio")
    audio_path = os.path.join(work_dir, 'narration.mp3')
    download_file(audio_url, audio_path)

    # Step 3: Concatenate clips
    concat_path = os.path.join(work_dir, 'concatenated.mp4')
    concatenate_clips(local_clips, concat_path, width, height, fps)

    # Step 4: Replace audio
    audio_mixed_path = os.path.join(work_dir, 'with_audio.mp4')
    replace_audio(concat_path, audio_path, audio_mixed_path)

    # Step 5: Burn subtitles
    if subtitles and subtitles.strip():
        burn_subtitles(audio_mixed_path, subtitles, output_path)
    else:
        # No subtitles, just copy
        import shutil
        shutil.copy(audio_mixed_path, output_path)

    # Get final video info
    duration = get_video_duration(output_path)
    file_size = os.path.getsize(output_path)

    return {
        'duration': duration,
        'file_size': file_size,
        'resolution': f'{width}x{height}',
        'fps': fps
    }
