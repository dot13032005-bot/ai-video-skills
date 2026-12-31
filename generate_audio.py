import asyncio
import edge_tts
import os

# Configuration for voices
VOICES = {
    "Narrator": "en-US-EmmaNeural",
    "Bao": "en-US-ChristopherNeural",
    "Pip": "en-US-AnaNeural",
    "Barney": "en-US-RogerNeural",
    "Momo": "en-US-JennyNeural",
    "Leo": "en-US-GuyNeural",
    "Cappy": "en-US-AndrewNeural"
}

# Scene script
script = [
    ("Narrator", "Deep in the sunny, lush bamboo forest, Bao the panda is exploring when he stumbles upon a mysterious, glowing giant bamboo shoot."),
    ("Bao", "Oh my! What a magnificent bamboo shoot!"),
    ("Narrator", "His friends Pip, Barney, Momo, Leo, and Cappy quickly gather around, curious."),
    ("Pip", "Wow! It's shimmering!"),
    ("Barney", "What could it be?"),
    ("Narrator", "Suddenly, the shoot rockets up like a fiery blast, snaps its roots, and starts rolling down the forest slope."),
    ("Leo", "Look out! It's taking off!"),
    ("Momo", "It’s rolling! Run!"),
    ("Narrator", "The friends race after it, tumbling over wooden bridges and bouncing off rocks in a chaotic, funny chase. Momo zips through vines to get ahead, while Barney tries to stop it with his strength but finds himself riding it like a surfboard."),
    ("Barney", "Whoa! Hang on! This is no surfboard!"),
    ("Narrator", "The bamboo heads straight for Cappy's precious flower garden. Calm as ever, Cappy tosses a sturdy vine to Leo and Bao."),
    ("Cappy", "Quick, catch this!"),
    ("Narrator", "Together, they heave the vine, giving the bamboo a massive nudge just in time."),
    ("Narrator", "The giant bamboo lands safely in a clearing, planting its roots deep into the ground. As it settles, it bursts into beautiful, glowing leaves, forming a perfect treehouse."),
    ("Pip", "It’s a treehouse!"),
    ("Bao", "Best. Adventure. Ever."),
    ("Narrator", "And so, the forest has a magical new home for our friends to play.")
]

async def generate():
    if not os.path.exists("output/ep1_audio"):
        os.makedirs("output/ep1_audio")
    
    for i, (character, text) in enumerate(script):
        voice = VOICES.get(character, "en-US-EmmaNeural")
        filename = f"output/ep1_audio/scene_{i:02d}_{character}.mp3"
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(filename)
        print(f"Generated {filename}")

asyncio.run(generate())
