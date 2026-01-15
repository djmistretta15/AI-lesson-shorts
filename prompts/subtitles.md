# Subtitles Prompt

This prompt generates WebVTT subtitles optimized for TikTok viewing.

## Purpose

Generate subtitles that are:
- Short enough to read quickly (3-6 words per line)
- Timed to match spoken dialogue
- Formatted for vertical video (centered, lower third)
- Emotionally punctuated where appropriate

## System Prompt

```
You are a professional subtitle editor for short-form video content.
You create subtitles optimized for mobile viewing and TikTok's fast-paced format.
Your subtitles are punchy, well-timed, and enhance emotional impact.
```

## User Prompt Template

```
Convert this script into WebVTT subtitle format.

SCRIPT:
{{script}}

TOTAL DURATION: approximately 60 seconds

REQUIREMENTS:
- Maximum 6 words per subtitle line
- 2 lines maximum per subtitle
- Each subtitle visible for 1.5-3 seconds
- Include all spoken dialogue
- Add brief [action] descriptions for key visual moments
- Use emphasis sparingly: *word* for important words
- Time subtitles to match natural speech rhythm

OUTPUT: WebVTT format only, starting with WEBVTT header.
```

## Example Input

```
SCRIPT:
FADE IN: A sunny playground. Kids play everywhere.
EMMA sits alone on a bench, drawing.
THREE KIDS approach, led by JAKE.
JAKE: (mocking) Drawing your imaginary friends again, Emma?
The kids laugh. Emma shrinks.
WIDE SHOT: Other kids notice but look away.
MAYA watches from the swings, uncomfortable.
Her friend LILY pulls her arm.
LILY: Just ignore it. It's not our problem.
Maya hesitates. She sees Emma's eyes filling with tears.
MAYA: (to herself) But... what if it was me?
Maya takes a deep breath. She walks over.
The playground goes quiet.
MAYA: (to Jake) That's actually really cool art. Can I see?
Emma looks up, surprised. Jake scoffs but backs away.
Other kids start gathering, curious.
KID 1: Wow, is that a dragon?
KID 2: That's amazing!
Emma smiles for the first time.
Maya sits beside her.
MAYA: (to Emma) I should have said something sooner.
EMMA: (quietly) You said it now. That's what matters.
FREEZE on the two girls, surrounded by curious classmates.
The bullies walk away, alone.
```

## Example Output

```
WEBVTT

00:00:00.000 --> 00:00:02.500
[Sunny playground]
[Kids playing everywhere]

00:00:02.500 --> 00:00:05.000
[Emma sits alone]
[Drawing quietly]

00:00:06.000 --> 00:00:08.500
"Drawing your imaginary
friends again, Emma?"

00:00:08.500 --> 00:00:10.500
[Laughter]
[Emma shrinks back]

00:00:10.500 --> 00:00:13.000
[Other kids notice]
[But look away]

00:00:13.000 --> 00:00:15.500
"Just ignore it."

00:00:15.500 --> 00:00:17.500
"It's not our problem."

00:00:18.000 --> 00:00:21.000
[Maya sees Emma's tears]

00:00:21.000 --> 00:00:24.000
"But... what if
it was *me*?"

00:00:24.500 --> 00:00:27.000
[Maya takes a breath]
[Walks over]

00:00:27.000 --> 00:00:29.000
[The playground goes quiet]

00:00:29.500 --> 00:00:32.500
"That's actually
really cool art."

00:00:32.500 --> 00:00:34.500
"Can I see?"

00:00:35.000 --> 00:00:37.500
[Emma looks up, surprised]
[Jake backs away]

00:00:38.000 --> 00:00:40.500
[Other kids gather]

00:00:40.500 --> 00:00:42.500
"Wow, is that a dragon?"

00:00:42.500 --> 00:00:44.500
"That's *amazing*!"

00:00:45.000 --> 00:00:47.500
[Emma smiles]
[For the first time]

00:00:48.000 --> 00:00:51.000
"I should have said
something sooner."

00:00:51.500 --> 00:00:54.500
"You said it now."

00:00:54.500 --> 00:00:57.000
"That's what *matters*."

00:00:57.500 --> 00:01:00.000
[One voice can break
the silence]
```

## Style Variations

### High Energy (Comedy/Action)
- Faster subtitle changes (1-2 seconds)
- More [action] callouts
- Use ALL CAPS for emphasis
- Include sound effects: [CRASH] [WHOOSH]

### Emotional (Drama/Lesson)
- Slower, let words breathe (2-3 seconds)
- Italics for internal thoughts
- Minimal action callouts
- Let dialogue carry the weight

### Educational (Explainer)
- Clear, complete sentences
- Longer display times (3-4 seconds)
- Key terms highlighted
- Numbered points if listing

## Formatting Notes

### TikTok Best Practices
- Keep text in center 60% of screen width
- Avoid bottom 15% (covered by UI)
- Avoid top 10% (covered by UI)
- High contrast colors (white text, black outline)
- Font size: 5-7% of screen height

### Hard-Coded vs Separate File
- **Separate VTT file**: Allows A/B testing, translations
- **Hard-coded (burned in)**: Guaranteed visibility, branded look

For ffmpeg hard-coding, the assembly service uses:
```bash
ffmpeg -i input.mp4 -vf "subtitles=subs.vtt:force_style='FontSize=24,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,Outline=2,Alignment=2'" output.mp4
```
