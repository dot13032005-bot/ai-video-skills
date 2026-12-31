import os
import torch
from diffusers import StableDiffusionPipeline

# Đảm bảo dùng cuda nếu có, hoặc cpu nếu không
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# Sử dụng model nhẹ hơn hoặc model standard tùy cấu hình
model_id = "runwayml/stable-diffusion-v1-5"
pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float16 if device == "cuda" else torch.float32)
pipe = pipe.to(device)

consistency = (
    "Vibrant 3D cartoon, bright, sunny, high quality, children's animation, 16:9, "
    "characters: Bao is a plump panda with a small red scarf, "
    "Pip is a brown squirrel with a large bushy tail and a green vest, "
    "Barney is a brave honey badger with black and white stripes and an explorer belt, "
    "Momo is a playful baby monkey wearing a small pilot's cap, "
    "Leo is a friendly lion cub with a fluffy golden mane, "
    "Cappy is a calm capybara with a small orange on its head."
)

prompts = {
    "scene_01.png": f"Wide shot, bamboo forest, Bao the panda finds a glowing giant bamboo shoot, all 6 friends gathered, {consistency}",
    "scene_05.png": f"Wide shot, giant bamboo blooming into a glowing treehouse in a clearing, all 6 friends playing happily, {consistency}"
}

os.makedirs("output/ep1_frames", exist_ok=True)

for filename, prompt in prompts.items():
    print(f"Generating {filename}...")
    image = pipe(prompt).images[0]
    image.save(os.path.join("output/ep1_frames", filename))
    print(f"Saved {filename}")

