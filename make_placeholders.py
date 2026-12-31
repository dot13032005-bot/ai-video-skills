import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("output/ep1_frames", exist_ok=True)

descriptions = [
    "Scene 1: Bamboo Forest & Glowing Shoot",
    "Scene 2: Bamboo Rockets & Snaps Roots",
    "Scene 3: The Funny Chase",
    "Scene 4: Saving Cappy's Garden",
    "Scene 5: The Glowing Treehouse"
]

colors = [(34, 139, 34), (255, 140, 0), (220, 20, 60), (70, 130, 180), (147, 112, 219)]

for i, (desc, col) in enumerate(zip(descriptions, colors)):
    img = Image.new('RGB', (1280, 720), color=col)
    d = ImageDraw.Draw(img)
    # Vẽ chữ đơn giản lên ảnh
    d.text((100, 300), f"EPISODE 1 - SCENE {i+1}", fill=(255, 255, 255))
    d.text((100, 360), desc, fill=(255, 255, 255))
    img.save(f"output/ep1_frames/scene_{i+1}.png")
    print(f"Created output/ep1_frames/scene_{i+1}.png")

