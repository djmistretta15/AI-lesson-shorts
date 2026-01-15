# AI Lesson Shorts

Automated pipeline for creating educational TikTok videos that teach moral lessons to kids.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              n8n ORCHESTRATOR                                │
│                         (The Nervous System)                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌──────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│   │  CRON    │───▶│ PICK LESSON  │───▶│ SCRIPTWRITER │───▶│  SHOT LIST   │  │
│   │ Trigger  │    │ (DB/Sheet)   │    │  (Gemini)    │    │  (Gemini)    │  │
│   └──────────┘    └──────────────┘    └──────────────┘    └──────────────┘  │
│                                                                    │         │
│                                                                    ▼         │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌─────────┐   │
│   │   UPLOAD     │◀───│   ASSEMBLE   │◀───│ VIDEO CLIPS  │◀───│ ANCHORS │   │
│   │  (TikTok)    │    │   (ffmpeg)   │    │ (Veo/Pika)   │    │ (Nano)  │   │
│   └──────────────┘    └──────────────┘    └──────────────┘    └─────────┘   │
│         │                    ▲                                              │
│         │              ┌─────┴─────┐                                        │
│         │              │   AUDIO   │                                        │
│         │              │   (TTS)   │                                        │
│         │              └───────────┘                                        │
│         ▼                                                                   │
│   ┌──────────────┐                                                          │
│   │   SCHEDULE   │  ← Random offset for natural posting                     │
│   │   (8-10am)   │                                                          │
│   └──────────────┘                                                          │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Components

| Layer | Component | Technology | Purpose |
|-------|-----------|------------|---------|
| **Source** | Lesson DB | PostgreSQL/Sheets/CSV | Store moral lessons with metadata |
| **AI** | Scriptwriter | Gemini 3 Pro | Generate 60-second scripts |
| **AI** | Shot List | Gemini 3 Pro | Break script into visual scenes |
| **AI** | Character Anchors | Nano Banana | Generate consistent character refs |
| **AI** | Video Clips | Veo 3.1 / Pika / Runway | Render 6-8 second video chunks |
| **AI** | Narration | Gemini Audio / ElevenLabs | Text-to-speech for dialogue |
| **Assembly** | Video Stitcher | Python + ffmpeg | Combine clips, audio, subtitles |
| **Distribution** | Upload | TikTok Content API | Publish to TikTok |

## Directory Structure

```
AI-lesson-shorts/
├── n8n/
│   └── workflow.json          # Main n8n workflow (import this)
├── prompts/
│   ├── scriptwriter.md        # Gemini scriptwriting prompt
│   ├── shot_list.md           # Scene breakdown prompt
│   └── subtitles.md           # Caption generation prompt
├── assembly-service/
│   ├── app.py                 # Flask API for video assembly
│   ├── ffmpeg_utils.py        # ffmpeg helper functions
│   └── requirements.txt       # Python dependencies
├── lessons/
│   ├── schema.sql             # Database schema
│   └── sample_lessons.csv     # Starter lesson data
├── config/
│   ├── .env.example           # Environment variables template
│   └── credentials.md         # API setup guide
└── docs/
    └── architecture.md        # Detailed system design
```

## Quick Start

### 1. Set up the Assembly Service

```bash
cd assembly-service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

### 2. Import n8n Workflow

1. Open n8n
2. Go to Workflows → Import from File
3. Select `n8n/workflow.json`
4. Configure credentials for each node

### 3. Configure API Keys

Copy `config/.env.example` to `.env` and fill in:
- `GEMINI_API_KEY`
- `TIKTOK_ACCESS_TOKEN`
- `NANO_BANANA_ENDPOINT`
- `VIDEO_MODEL_API_KEY`

### 4. Load Sample Lessons

```bash
# For PostgreSQL
psql -d lessons_db -f lessons/schema.sql

# Or just use the CSV with Google Sheets
```

### 5. Run!

Activate the n8n workflow. It will:
1. Wake up on schedule (default: every 2 hours)
2. Pick the next unused lesson
3. Generate script → scenes → clips → audio → video
4. Upload to TikTok with randomized timing

## Phased Rollout

| Phase | Goal | Manual Steps |
|-------|------|--------------|
| **1** | Proof of concept | Trigger manually, test each API |
| **2** | Full automation | All nodes wired, end-to-end for 1 video |
| **3** | Scale | 5-10 videos/day with rate limiting |
| **4** | Safety | Human review step before upload |

## API Endpoints (Assembly Service)

### POST /assemble
Combines video clips, audio, and subtitles into final video.

```json
{
  "clips": [
    {"sceneId": 1, "url": "https://...clip1.mp4"},
    {"sceneId": 2, "url": "https://...clip2.mp4"}
  ],
  "audioUrl": "https://...narration.mp3",
  "subtitleFile": "WEBVTT\n\n00:00:00.000 --> 00:00:05.000\nOnce upon a time...",
  "title": "The Bystander",
  "moral": "Speak up when you see wrong."
}
```

Response:
```json
{
  "success": true,
  "videoUrl": "https://storage.../final-video.mp4",
  "duration": 58.5,
  "resolution": "1080x1920"
}
```

## License

MIT
