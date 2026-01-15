# API Credentials Setup Guide

This guide walks you through obtaining and configuring all the API keys needed for the AI Lesson Shorts pipeline.

## Table of Contents
1. [Google Gemini API](#1-google-gemini-api)
2. [TikTok Content Posting API](#2-tiktok-content-posting-api)
3. [Video Generation APIs](#3-video-generation-apis)
4. [Text-to-Speech APIs](#4-text-to-speech-apis)
5. [Cloud Storage](#5-cloud-storage)
6. [n8n Configuration](#6-n8n-configuration)

---

## 1. Google Gemini API

Used for: Scriptwriting, shot list generation, subtitle creation

### Steps:
1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Click "Get API key"
3. Create a new project or select existing
4. Copy the API key

### Configuration:
```
GEMINI_API_KEY=AIza...your-key-here
```

### n8n Setup:
1. In n8n, go to Credentials
2. Add new "HTTP Query Auth" credential
3. Name: "Gemini API Key"
4. Parameter name: `key`
5. Value: Your API key

### Usage Limits:
- Free tier: 60 requests/minute
- Pay-as-you-go: Higher limits

---

## 2. TikTok Content Posting API

Used for: Uploading videos to TikTok

### Prerequisites:
- TikTok Business Account or Creator Account
- App approved for Content Posting API access

### Steps:
1. Go to [TikTok Developers](https://developers.tiktok.com/)
2. Create a new app
3. Request "Content Posting API" scope
4. Wait for approval (may take a few days)
5. Complete OAuth flow to get access token

### OAuth Flow:
```bash
# 1. Direct user to authorization URL
https://www.tiktok.com/v2/auth/authorize/?client_key=YOUR_CLIENT_KEY&scope=video.upload,video.publish&response_type=code&redirect_uri=YOUR_REDIRECT_URI

# 2. Exchange code for tokens
curl -X POST 'https://open.tiktokapis.com/v2/oauth/token/' \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -d 'client_key=YOUR_CLIENT_KEY&client_secret=YOUR_CLIENT_SECRET&code=AUTH_CODE&grant_type=authorization_code&redirect_uri=YOUR_REDIRECT_URI'
```

### Configuration:
```
TIKTOK_CLIENT_KEY=your-client-key
TIKTOK_CLIENT_SECRET=your-client-secret
TIKTOK_ACCESS_TOKEN=your-access-token
TIKTOK_REFRESH_TOKEN=your-refresh-token
```

### Token Refresh:
Access tokens expire. Set up automatic refresh in n8n or use:
```bash
curl -X POST 'https://open.tiktokapis.com/v2/oauth/token/' \
  -d 'client_key=YOUR_CLIENT_KEY&client_secret=YOUR_CLIENT_SECRET&grant_type=refresh_token&refresh_token=YOUR_REFRESH_TOKEN'
```

---

## 3. Video Generation APIs

Choose one or more of these services:

### Option A: Google Veo (Recommended)
1. Apply for access at [Google Labs](https://labs.google/)
2. Currently in limited preview
3. API endpoint: TBD (use VideoFX until API available)

### Option B: Pika Labs
1. Go to [Pika Labs](https://pika.art/)
2. Sign up for API access
3. API endpoint: `https://api.pika.art/v1`

### Option C: Runway Gen-3
1. Go to [Runway](https://runwayml.com/)
2. Subscribe to Pro plan for API access
3. Get API key from account settings
4. API endpoint: `https://api.runwayml.com/v1`

### Option D: Luma Dream Machine
1. Go to [Luma AI](https://lumalabs.ai/dream-machine)
2. Apply for API access
3. API endpoint: `https://api.lumalabs.ai/v1`

### Configuration:
```
VIDEO_MODEL_ENDPOINT=https://api.your-chosen-service.com/v1
VIDEO_MODEL_API_KEY=your-api-key
```

---

## 4. Text-to-Speech APIs

### Option A: ElevenLabs (Recommended)
1. Go to [ElevenLabs](https://elevenlabs.io/)
2. Create account
3. Get API key from Profile → API Keys
4. API endpoint: `https://api.elevenlabs.io/v1`

```
TTS_ENDPOINT=https://api.elevenlabs.io/v1
TTS_API_KEY=your-elevenlabs-key
```

### Option B: Google Cloud TTS
1. Enable Cloud Text-to-Speech API in GCP Console
2. Create service account with TTS access
3. Download JSON key file

```
TTS_ENDPOINT=https://texttospeech.googleapis.com/v1
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json
```

### Option C: Gemini Audio (Coming Soon)
- Native audio generation in Gemini
- Will use same API key as Gemini text

---

## 5. Cloud Storage

For storing generated videos before TikTok upload.

### Option A: AWS S3
1. Create S3 bucket in AWS Console
2. Create IAM user with S3 access
3. Generate access keys

```
STORAGE_TYPE=s3
S3_BUCKET=your-bucket-name
AWS_ACCESS_KEY_ID=AKIA...
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_REGION=us-east-1
```

Bucket policy (make videos publicly readable):
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadVideos",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::your-bucket-name/videos/*"
    }
  ]
}
```

### Option B: Google Cloud Storage
1. Create GCS bucket in Cloud Console
2. Create service account with Storage Admin role
3. Download JSON key file

```
STORAGE_TYPE=gcs
GCS_BUCKET=your-bucket-name
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json
```

### Option C: Local Storage
For development/testing only:
```
STORAGE_TYPE=local
BASE_URL=http://your-server-ip:5000
```

---

## 6. n8n Configuration

### Environment Variables
Set these in your n8n instance:

```bash
# If using n8n Cloud
# Go to Settings → Environment Variables

# If self-hosting n8n
export NANO_BANANA_ENDPOINT=http://localhost:8080
export VIDEO_MODEL_ENDPOINT=https://api.videomodel.com/v1
export TTS_ENDPOINT=https://api.elevenlabs.io/v1
export ASSEMBLY_SERVICE_URL=http://localhost:5000
```

### Credentials to Create in n8n

| Credential Name | Type | Usage |
|----------------|------|-------|
| Gemini API Key | HTTP Query Auth | Scriptwriter, Subtitles nodes |
| Lessons Database | PostgreSQL | Pick Lesson, Mark Used nodes |
| Video Model Auth | HTTP Header Auth | Generate Clip node |
| TTS Auth | HTTP Header Auth | Generate Audio node |

### Creating PostgreSQL Credential
1. Go to Credentials → Add Credential
2. Search for "PostgreSQL"
3. Fill in:
   - Host: `localhost` (or your DB host)
   - Database: `lessons_db`
   - User: your username
   - Password: your password
   - Port: `5432`
   - SSL: Disable (for local) or Enable (for cloud)

---

## Security Best Practices

1. **Never commit credentials to git**
   - Use `.env` files (in `.gitignore`)
   - Use n8n's built-in credential storage

2. **Rotate keys regularly**
   - Set calendar reminders
   - Update credentials in all services

3. **Use least privilege**
   - Give APIs only the permissions they need
   - Use separate keys for dev/prod

4. **Monitor usage**
   - Set up billing alerts
   - Watch for unusual API activity

---

## Troubleshooting

### "401 Unauthorized" errors
- Check API key is correct
- Verify key hasn't expired
- Ensure proper header format

### "429 Too Many Requests"
- Add delays between API calls in n8n
- Upgrade to higher tier if needed
- Implement exponential backoff

### TikTok upload fails
- Check video meets requirements (≤60s, 9:16, ≤287MB)
- Verify OAuth token isn't expired
- Ensure video URL is publicly accessible

### Video generation timeout
- Increase timeout in n8n HTTP Request node
- Check video model service status
- Try smaller/shorter generations first
