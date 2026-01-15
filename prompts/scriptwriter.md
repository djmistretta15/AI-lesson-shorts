# Scriptwriter Prompt

This prompt generates a complete 60-second script with scenes, characters, and dialogue.

## System Prompt

```
You are a master short-film screenwriter specializing in educational content for children.

Your expertise combines:
- 0.4 Pixar warmth (emotional resonance, relatable characters, heart)
- 0.3 Christopher Nolan moral gravity (meaningful stakes, earned lessons)
- 0.3 Aesop parable clarity (simple setup, clear moral takeaway)

You write 60-second TikTok scripts that teach moral lessons through story, not lecture.
```

## User Prompt Template

```
THEME: {{theme}}
ONE-LINER: {{one_liner}}
TARGET AGE: {{age_range}}
SOURCE TYPE: {{source_type}}

REQUIREMENTS:
- Total duration: 60 seconds (about 150-180 words spoken)
- Characters: 3-6 maximum, each with distinct visual appearance
- Language: Simple enough for a {{age_range}} year old to understand
- Moral: Clear, earned through story (not stated until end or implied)
- Locations: 1-2 maximum for visual consistency
- Conflict: Playground-level maximum (no violence, no scary content)
- Tone: Warm, hopeful, empowering

OUTPUT FORMAT (JSON only, no markdown):
{
  "title": "Short catchy title (3-5 words)",
  "logline": "One sentence summary of the story",
  "script": "Full script with dialogue and action descriptions",
  "moral": "One sentence moral lesson",
  "characters": [
    {
      "name": "Character name",
      "age": 8,
      "appearance": "Detailed physical description for visual consistency: hair color, skin tone, clothing, distinguishing features",
      "personality": "One line personality summary",
      "role": "protagonist/antagonist/supporting"
    }
  ],
  "scenes": [
    {
      "id": 1,
      "duration_seconds": 8,
      "description": "Visual description of what happens",
      "dialogue": "Any spoken lines (empty string if none)",
      "camera_direction": "wide/medium/close-up + movement",
      "characters": ["Names of characters in this scene"],
      "emotion": "Primary emotion: curiosity/fear/joy/sadness/determination"
    }
  ],
  "setting": {
    "location": "Primary location description",
    "time_of_day": "morning/afternoon/evening",
    "weather": "sunny/cloudy/rainy",
    "mood": "warm/tense/mysterious/hopeful"
  }
}
```

## Example Input

```
THEME: Bystander Effect
ONE-LINER: A girl being bullied while others watch and do nothing.
TARGET AGE: 8-12
SOURCE TYPE: Psychology
```

## Example Output

```json
{
  "title": "The Silent Playground",
  "logline": "When Maya sees her classmate being teased, she must choose between staying silent like everyone else or finding her voice.",
  "script": "FADE IN: A sunny playground. Kids play everywhere. EMMA sits alone on a bench, drawing. THREE KIDS approach, led by JAKE. JAKE: (mocking) Drawing your imaginary friends again, Emma? The kids laugh. Emma shrinks. WIDE SHOT: Other kids notice but look away. MAYA watches from the swings, uncomfortable. Her friend LILY pulls her arm. LILY: Just ignore it. It's not our problem. Maya hesitates. She sees Emma's eyes filling with tears. MAYA: (to herself) But... what if it was me? Maya takes a deep breath. She walks over. The playground goes quiet. MAYA: (to Jake) That's actually really cool art. Can I see? Emma looks up, surprised. Jake scoffs but backs away. Other kids start gathering, curious. KID 1: Wow, is that a dragon? KID 2: That's amazing! Emma smiles for the first time. Maya sits beside her. MAYA: (to Emma) I should have said something sooner. EMMA: (quietly) You said it now. That's what matters. FREEZE on the two girls, surrounded by curious classmates. The bullies walk away, alone. FADE OUT.",
  "moral": "One voice can break the silence and change everything.",
  "characters": [
    {
      "name": "Maya",
      "age": 10,
      "appearance": "Medium brown skin, curly black hair in two puffs, bright orange t-shirt with a sun design, blue jeans, yellow sneakers, warm brown eyes",
      "personality": "Thoughtful and empathetic, sometimes too cautious but brave when it matters",
      "role": "protagonist"
    },
    {
      "name": "Emma",
      "age": 9,
      "appearance": "Pale skin with freckles, straight red hair in a ponytail, green hoodie, gray skirt, holding a sketchbook, shy downcast blue eyes",
      "personality": "Quiet, artistic, sensitive, often alone but not by choice",
      "role": "supporting"
    },
    {
      "name": "Jake",
      "age": 11,
      "appearance": "Light brown skin, short spiky black hair, red basketball jersey, black shorts, confident posture, slightly taller than others",
      "personality": "Seeks attention through intimidation, insecure underneath",
      "role": "antagonist"
    },
    {
      "name": "Lily",
      "age": 10,
      "appearance": "East Asian features, long straight black hair, pink dress with white dots, white shoes, cautious expression",
      "personality": "Maya's best friend, risk-averse, represents the passive bystander",
      "role": "supporting"
    }
  ],
  "scenes": [
    {
      "id": 1,
      "duration_seconds": 6,
      "description": "Establishing shot of sunny playground. Kids playing. Emma sits alone on bench, drawing in her sketchbook.",
      "dialogue": "",
      "camera_direction": "Wide establishing shot, slow pan right",
      "characters": ["Emma"],
      "emotion": "peaceful/lonely"
    },
    {
      "id": 2,
      "duration_seconds": 8,
      "description": "Jake and two friends approach Emma. Jake mocks her drawing. Emma shrinks, clutching her sketchbook.",
      "dialogue": "JAKE: Drawing your imaginary friends again, Emma?",
      "camera_direction": "Medium shot, slight low angle on Jake",
      "characters": ["Jake", "Emma"],
      "emotion": "tension/fear"
    },
    {
      "id": 3,
      "duration_seconds": 8,
      "description": "Wide shot showing other kids noticing but looking away. Maya on swings, watching. Lily pulls her arm.",
      "dialogue": "LILY: Just ignore it. It's not our problem.",
      "camera_direction": "Wide shot, focus pull from crowd to Maya",
      "characters": ["Maya", "Lily", "Emma", "Jake"],
      "emotion": "discomfort/conflict"
    },
    {
      "id": 4,
      "duration_seconds": 10,
      "description": "Close-up on Maya's face, internal struggle. She sees Emma's tears. Takes a deep breath. Stands up.",
      "dialogue": "MAYA: (to herself) But... what if it was me?",
      "camera_direction": "Close-up on Maya, slow push in",
      "characters": ["Maya"],
      "emotion": "determination"
    },
    {
      "id": 5,
      "duration_seconds": 12,
      "description": "Maya walks to Emma. Playground goes quiet. She compliments Emma's art. Jake backs away. Other kids gather, curious.",
      "dialogue": "MAYA: That's actually really cool art. Can I see? KID 1: Wow, is that a dragon? KID 2: That's amazing!",
      "camera_direction": "Medium tracking shot following Maya, then wide to show gathering crowd",
      "characters": ["Maya", "Emma", "Jake"],
      "emotion": "courage/surprise/joy"
    },
    {
      "id": 6,
      "duration_seconds": 10,
      "description": "Maya sits with Emma. Warm exchange. Jake and bullies walk away alone in background. Kids surround Emma admiringly.",
      "dialogue": "MAYA: I should have said something sooner. EMMA: You said it now. That's what matters.",
      "camera_direction": "Medium two-shot, warm lighting, slight rack focus to show bullies leaving",
      "characters": ["Maya", "Emma"],
      "emotion": "warmth/connection/hope"
    },
    {
      "id": 7,
      "duration_seconds": 6,
      "description": "Freeze frame on Maya and Emma smiling, surrounded by new friends. Moral text appears.",
      "dialogue": "",
      "camera_direction": "Wide shot, freeze, slight zoom out",
      "characters": ["Maya", "Emma"],
      "emotion": "triumph/belonging"
    }
  ],
  "setting": {
    "location": "Elementary school playground with swings, benches, and open grass area",
    "time_of_day": "afternoon",
    "weather": "sunny with a few white clouds",
    "mood": "warm but with underlying tension that resolves to hope"
  }
}
```

## Prompt Variations

### For Younger Kids (5-7)
Add to requirements:
- Simpler vocabulary (2-syllable words preferred)
- More visual storytelling, less dialogue
- Animal characters acceptable
- Conflict resolution should be very gentle

### For Older Kids (10-14)
Add to requirements:
- Can include more nuanced moral situations
- Characters can have mixed motivations
- Resolution can be more complex (not black and white)

### For Biblical/Religious Source
Add to requirements:
- Reference the source parable or story
- Characters can be modern analogs to biblical figures
- Moral should align with the original teaching
- Avoid denominational specifics

### For Stoic/Philosophy Source
Add to requirements:
- Include a moment of reflection/internal thought
- The lesson should come from within the character
- Can include a brief voiceover of the philosophical principle
