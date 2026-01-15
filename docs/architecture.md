# System Architecture

Detailed technical design for the AI Lesson Shorts pipeline.

## High-Level Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                                    DATA FLOW                                         │
└─────────────────────────────────────────────────────────────────────────────────────┘

    TRIGGER          CONTENT           AI GENERATION        ASSEMBLY        OUTPUT
    ───────          ───────           ─────────────        ────────        ──────

    ┌───────┐       ┌─────────┐       ┌──────────────┐     ┌─────────┐    ┌────────┐
    │ Cron  │──────▶│  Lesson │──────▶│  Scriptwriter│     │ ffmpeg  │    │ TikTok │
    │ 2hrs  │       │   DB    │       │   (Gemini)   │     │ Service │    │  API   │
    └───────┘       └─────────┘       └──────┬───────┘     └────┬────┘    └────────┘
                                             │                   │
                                             ▼                   │
                                      ┌──────────────┐           │
                                      │  Character   │           │
                                      │   Anchors    │           │
                                      │ (NanoBanana) │           │
                                      └──────┬───────┘           │
                                             │                   │
                                             ▼                   │
                                      ┌──────────────┐           │
                                      │    Video     │───────────┤
                                      │  Generation  │   clips   │
                                      │ (Veo/Pika)   │           │
                                      └──────────────┘           │
                                             │                   │
                                      ┌──────┴──────┐            │
                                      │             │            │
                                      ▼             ▼            │
                               ┌──────────┐ ┌───────────┐        │
                               │  Audio   │ │ Subtitles │────────┤
                               │  (TTS)   │ │ (Gemini)  │        │
                               └──────────┘ └───────────┘        │
                                      │             │            │
                                      └──────┬──────┘            │
                                             │                   │
                                             ▼                   ▼
                                      ┌─────────────────────────────┐
                                      │      ASSEMBLY SERVICE       │
                                      │  (concat + mix + subtitle)  │
                                      └──────────────┬──────────────┘
                                                     │
                                                     ▼
                                              ┌────────────┐
                                              │   Final    │
                                              │   Video    │
                                              │  (9:16)    │
                                              └────────────┘
```

## Component Details

### 1. Scheduler (n8n Cron)
- **Frequency**: Every 2 hours (adjustable)
- **Purpose**: Initiates pipeline run
- **Output**: Timestamp for logging

### 2. Lesson Source
- **Primary**: PostgreSQL database
- **Alternative**: Google Sheets (via n8n node)
- **Schema**: See `lessons/schema.sql`
- **Selection Logic**:
  ```sql
  SELECT * FROM lessons
  WHERE used = false
  ORDER BY id LIMIT 1
  ```

### 3. Scriptwriter (Gemini 3 Pro)
- **Input**: Theme, one-liner, age range
- **Output**: JSON with script, characters, scenes
- **Model**: `gemini-2.0-flash` (or `gemini-pro`)
- **Temperature**: 0.8 (creative but consistent)
- **Max Tokens**: 4096

**Response Structure:**
```json
{
  "title": "...",
  "logline": "...",
  "script": "...",
  "moral": "...",
  "characters": [...],
  "scenes": [...],
  "setting": {...}
}
```

### 4. Character Anchor Generator (Nano Banana)
- **Purpose**: Consistent character appearance across scenes
- **Input**: Character description from script
- **Output**: 3 reference images (front, side, action)
- **Format**: PNG, 1024x1024

### 5. Video Generator (Veo/Pika/Runway)
- **Input per scene**:
  - Scene description
  - Duration (6-12 seconds)
  - Camera direction
  - Reference images
- **Output**: MP4 clip, 9:16 aspect ratio
- **Processing**: Sequential (rate limit aware)

### 6. Audio Generator (TTS)
- **Input**: Full script text
- **Output**: MP3 narration
- **Voice**: Child-appropriate narrator
- **Speed**: 1.0x (normal)

### 7. Subtitle Generator (Gemini)
- **Input**: Script text
- **Output**: WebVTT format
- **Constraints**:
  - 3-6 words per line
  - 2 lines max per subtitle
  - 1.5-3 second display time

### 8. Assembly Service (Python + ffmpeg)
- **Endpoint**: `POST /assemble`
- **Operations**:
  1. Download all clips
  2. Normalize to same codec/resolution
  3. Concatenate clips
  4. Replace audio track
  5. Burn in subtitles
  6. Export final 9:16 MP4

### 9. TikTok Uploader
- **API**: Content Posting API v2
- **Method**: Pull from URL
- **Scheduling**: Optional (0-120 min random offset)

---

## Data Models

### Lesson
```typescript
interface Lesson {
  id: number;
  uuid: string;
  theme: string;
  one_liner: string;
  source_type: 'bible' | 'stoic' | 'psychology' | 'fable' | 'modern';
  category: string;
  age_range: string;
  source_reference?: string;
  keywords: string[];
  difficulty: 'easy' | 'medium' | 'hard';
  used: boolean;
  posted_at?: Date;
  tiktok_post_id?: string;
}
```

### Script
```typescript
interface Script {
  title: string;
  logline: string;
  script: string;
  moral: string;
  characters: Character[];
  scenes: Scene[];
  setting: Setting;
}

interface Character {
  name: string;
  age: number;
  appearance: string;
  personality: string;
  role: 'protagonist' | 'antagonist' | 'supporting';
}

interface Scene {
  id: number;
  duration_seconds: number;
  description: string;
  dialogue: string;
  camera_direction: string;
  characters: string[];
  emotion: string;
}

interface Setting {
  location: string;
  time_of_day: string;
  weather: string;
  mood: string;
}
```

### Assembly Request
```typescript
interface AssemblyRequest {
  clips: Array<{
    sceneId: number;
    url: string;
  }>;
  audioUrl: string;
  subtitles: string;  // WebVTT content
  title: string;
  moral: string;
  outputFormat: {
    width: number;   // 1080
    height: number;  // 1920
    fps: number;     // 30
  };
}
```

---

## Error Handling

### Retry Strategy
| Component | Retries | Backoff | Timeout |
|-----------|---------|---------|---------|
| Gemini API | 3 | Exponential | 60s |
| Video Gen | 2 | Linear (60s) | 300s |
| TTS | 3 | Exponential | 120s |
| Assembly | 1 | - | 600s |
| TikTok | 3 | Exponential | 60s |

### Failure Modes

1. **Script Generation Fails**
   - Action: Log error, skip lesson, mark for review
   - Notification: Telegram/Email alert

2. **Video Generation Fails**
   - Action: Retry once, then save partial progress
   - Recovery: Manual intervention to regenerate scene

3. **Assembly Fails**
   - Action: Preserve clips, log ffmpeg error
   - Recovery: Re-run assembly with same inputs

4. **TikTok Upload Fails**
   - Action: Retry with exponential backoff
   - If persistent: Save video URL for manual upload

---

## Scaling Considerations

### Current Limits (Single Instance)
- ~5-10 videos per day
- Sequential video generation
- Single assembly service

### Scaling Path

**Phase 1: Parallel Generation**
- Run multiple video generation calls concurrently
- Requires higher API rate limits

**Phase 2: Queue-Based**
- Add Redis/RabbitMQ for job queuing
- Multiple assembly workers
- Decouple generation from upload

**Phase 3: Multi-Account**
- Multiple TikTok accounts
- Load balancer for assembly
- Distributed lesson database

---

## Monitoring

### Key Metrics
- Pipeline success rate
- Average generation time
- API cost per video
- TikTok engagement (views, likes)

### Logging
- n8n execution logs
- Assembly service logs (`/var/log/assembly/`)
- Database audit trail

### Alerts
- Pipeline failure
- API quota approaching
- Storage nearly full
- Lessons running low (<10 remaining)

---

## Security

### Credential Storage
- n8n built-in credential encryption
- Environment variables (not in code)
- Secrets manager for production

### Network Security
- HTTPS for all external APIs
- Internal services on private network
- Rate limiting on assembly endpoint

### Content Safety
- All scripts reviewed by Gemini safety filters
- Video model safety filters
- Optional human review step before upload
