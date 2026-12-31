from kokoro import KPipeline
import soundfile as sf
import os

# Initialize Kokoro Pipeline
pipeline = KPipeline(lang_code='a')

text = "Hello, welcome to my offline AI video studio."
# Using af_heart as it's a common default voice in Kokoro
generator = pipeline(text, voice='af_heart', speed=1)

for i, (gs, ps, audio) in enumerate(generator):
    output_path = r"D:\ai-video-studio\assets\voice\test_kokoro.wav"
    sf.write(output_path, audio, 24000)
    print(f"Audio saved to {output_path}")
    break
