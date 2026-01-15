# Shot List Prompt

This prompt takes a script and generates detailed shot-by-shot video generation instructions.

## Purpose

Use this prompt when you need to:
1. Break down an existing script into precise video model prompts
2. Generate more detailed camera/visual direction
3. Create reference image prompts for character consistency

## System Prompt

```
You are a cinematographer and storyboard artist for animated short films.
You translate scripts into precise visual instructions that AI video models can follow.
Your expertise: Pixar/DreamWorks visual storytelling, dynamic camera work, emotional lighting.
```

## User Prompt Template

```
Convert this script into detailed shot-by-shot video generation prompts.

SCRIPT:
{{script}}

CHARACTERS:
{{characters_json}}

SETTING:
{{setting_json}}

For each shot, provide:
{
  "shots": [
    {
      "shot_number": 1,
      "duration_seconds": 6,
      "video_prompt": "Detailed prompt for video generation model (50-100 words)",
      "reference_frame_prompt": "Prompt for generating a reference still image",
      "camera": {
        "type": "wide/medium/close-up/extreme-close-up",
        "movement": "static/pan-left/pan-right/push-in/pull-out/tracking/crane-up/crane-down",
        "angle": "eye-level/low-angle/high-angle/dutch-angle"
      },
      "lighting": {
        "type": "natural/dramatic/soft/rim/backlit",
        "time_of_day": "morning/afternoon/golden-hour/evening",
        "mood": "warm/cool/neutral/dramatic"
      },
      "characters_in_frame": ["character names"],
      "key_action": "Single sentence of the main action",
      "emotion_to_convey": "Primary emotion",
      "transition_to_next": "cut/dissolve/fade/match-cut"
    }
  ]
}
```

## Example Output

```json
{
  "shots": [
    {
      "shot_number": 1,
      "duration_seconds": 6,
      "video_prompt": "Wide establishing shot of a sunny elementary school playground. Children playing on swings and climbing structures in the background. Camera slowly pans right to reveal a wooden bench where a young girl with red hair sits alone, drawing in a sketchbook. Pixar-style 3D animation, warm afternoon lighting, blue sky with fluffy white clouds. Peaceful atmosphere with subtle isolation of the girl.",
      "reference_frame_prompt": "Wide shot of colorful elementary school playground, sunny day, wooden bench in foreground right, children playing in background, Pixar 3D animation style, warm golden afternoon light",
      "camera": {
        "type": "wide",
        "movement": "slow-pan-right",
        "angle": "eye-level"
      },
      "lighting": {
        "type": "natural",
        "time_of_day": "afternoon",
        "mood": "warm"
      },
      "characters_in_frame": ["Emma"],
      "key_action": "Emma draws alone while others play",
      "emotion_to_convey": "peaceful loneliness",
      "transition_to_next": "cut"
    },
    {
      "shot_number": 2,
      "duration_seconds": 8,
      "video_prompt": "Medium shot, slight low angle looking up at three children approaching. Leader is a confident boy in red basketball jersey, flanked by two others. They stop in front of camera, casting shadow. Boy smirks and speaks mockingly. Cut to reaction shot of red-haired girl shrinking back, clutching sketchbook protectively. Pixar 3D animation, tension building, shadows creating mild menace.",
      "reference_frame_prompt": "Medium low-angle shot of three children standing together, confident boy in red jersey center, two friends flanking, playground background slightly out of focus, Pixar 3D style, afternoon shadows",
      "camera": {
        "type": "medium",
        "movement": "static",
        "angle": "low-angle"
      },
      "lighting": {
        "type": "natural",
        "time_of_day": "afternoon",
        "mood": "slightly dramatic"
      },
      "characters_in_frame": ["Jake", "Emma"],
      "key_action": "Jake mocks Emma's drawing",
      "emotion_to_convey": "intimidation/fear",
      "transition_to_next": "cut"
    },
    {
      "shot_number": 3,
      "duration_seconds": 8,
      "video_prompt": "Wide shot of playground showing multiple children noticing the confrontation but deliberately looking away. Focus pulls to the swings where a girl with curly black hair in orange shirt watches, conflicted. Her friend in pink dress tugs her arm, urging her to ignore it. The watching girl's expression shifts from discomfort to inner conflict. Pixar 3D animation, warm lighting contrasting with tense situation.",
      "reference_frame_prompt": "Wide playground shot, children on swings in middle ground, two girls - one in orange shirt looking concerned, one in pink dress pulling her arm, other children visible but looking away, Pixar 3D style",
      "camera": {
        "type": "wide",
        "movement": "focus-pull",
        "angle": "eye-level"
      },
      "lighting": {
        "type": "natural",
        "time_of_day": "afternoon",
        "mood": "warm but tense"
      },
      "characters_in_frame": ["Maya", "Lily", "Emma", "Jake"],
      "key_action": "Maya sees the bullying, Lily urges her to ignore it",
      "emotion_to_convey": "moral conflict",
      "transition_to_next": "cut"
    },
    {
      "shot_number": 4,
      "duration_seconds": 10,
      "video_prompt": "Close-up on Maya's face. Her brown eyes dart between the bullying scene and her friend. Internal struggle visible. Brief flash cut to Emma's tearful eyes. Back to Maya. She takes a deep breath, her expression shifting from fear to determination. She stands up from the swing, the camera slowly pushing in as her resolve solidifies. Pixar 3D animation, emotional lighting, warm tones.",
      "reference_frame_prompt": "Close-up of young girl's face, curly black hair, brown skin, warm brown eyes showing determination, afternoon sunlight on face, Pixar 3D animation style, emotional expression",
      "camera": {
        "type": "close-up",
        "movement": "slow-push-in",
        "angle": "eye-level"
      },
      "lighting": {
        "type": "soft",
        "time_of_day": "afternoon",
        "mood": "emotional/warm"
      },
      "characters_in_frame": ["Maya"],
      "key_action": "Maya decides to act",
      "emotion_to_convey": "determination/courage",
      "transition_to_next": "match-cut"
    },
    {
      "shot_number": 5,
      "duration_seconds": 12,
      "video_prompt": "Medium tracking shot following Maya as she walks across the playground toward Emma and the bullies. The ambient playground noise seems to quiet. Other children stop and watch. Maya reaches Emma, stands beside her, and looks at the sketchbook. Her voice is kind and genuine as she compliments the art. Jake's smirk fades to confusion. Other children drift closer, curious. Wide shot as kids start gathering, praising the artwork. Pixar 3D animation, triumphant warm lighting.",
      "reference_frame_prompt": "Medium shot of two girls, one standing protectively next to seated girl with sketchbook, curious children gathering around, bully stepping back in background, playground setting, Pixar 3D style, warm triumphant lighting",
      "camera": {
        "type": "medium-to-wide",
        "movement": "tracking-then-static",
        "angle": "eye-level"
      },
      "lighting": {
        "type": "natural",
        "time_of_day": "afternoon",
        "mood": "triumphant/warm"
      },
      "characters_in_frame": ["Maya", "Emma", "Jake"],
      "key_action": "Maya breaks the silence, others follow",
      "emotion_to_convey": "courage/surprise/support",
      "transition_to_next": "cut"
    },
    {
      "shot_number": 6,
      "duration_seconds": 10,
      "video_prompt": "Medium two-shot of Maya sitting down next to Emma on the bench. Emma looks up with grateful surprise. They share a warm moment of connection. In the background, slightly out of focus, Jake and his friends walk away alone. The contrast is clear - the bullies isolated, Emma surrounded by new friends. Soft rack focus between the girls in foreground and retreating bullies. Pixar 3D animation, golden hour lighting, emotional warmth.",
      "reference_frame_prompt": "Two-shot of two young girls sitting on bench together, one with curly black hair, one with red hair holding sketchbook, both smiling warmly, playground background with children walking away, Pixar 3D style, golden hour lighting",
      "camera": {
        "type": "medium-two-shot",
        "movement": "static-with-rack-focus",
        "angle": "eye-level"
      },
      "lighting": {
        "type": "soft/golden",
        "time_of_day": "golden-hour",
        "mood": "warm/hopeful"
      },
      "characters_in_frame": ["Maya", "Emma"],
      "key_action": "Maya and Emma connect, bullies leave",
      "emotion_to_convey": "connection/hope/resolution",
      "transition_to_next": "dissolve"
    },
    {
      "shot_number": 7,
      "duration_seconds": 6,
      "video_prompt": "Wide shot pulling back to show Maya and Emma on the bench, now surrounded by several curious and friendly classmates. Everyone is smiling, looking at Emma's artwork. The frame freezes. Slight zoom out. Text overlay appears: 'One voice can break the silence.' Warm, golden afternoon lighting. Pixar 3D animation, triumphant and heartwarming ending.",
      "reference_frame_prompt": "Wide shot of group of diverse children gathered around bench, two girls center (one with curly black hair in orange, one with red hair), all smiling looking at sketchbook, sunny playground, Pixar 3D style, golden warm lighting, triumphant mood",
      "camera": {
        "type": "wide",
        "movement": "slow-pull-out-to-freeze",
        "angle": "slightly-high"
      },
      "lighting": {
        "type": "golden",
        "time_of_day": "golden-hour",
        "mood": "triumphant/warm"
      },
      "characters_in_frame": ["Maya", "Emma"],
      "key_action": "Freeze on happy ending",
      "emotion_to_convey": "triumph/belonging/hope",
      "transition_to_next": "fade-to-black"
    }
  ]
}
```

## Notes for Video Model Integration

Different video models need different prompt styles:

### Veo 3.1
- Prefers detailed scene descriptions
- Include style keywords: "Pixar style", "3D animation", "cinematic"
- Specify camera movement explicitly

### Pika
- Shorter, punchier prompts work better
- Focus on the main action
- Style transfer with reference images is strong

### Runway Gen-3
- Likes artistic direction
- Responds well to emotional keywords
- Good with specific camera movements

### Luma Dream Machine
- Best with visual descriptions
- Include lighting direction
- Consistency with reference images
