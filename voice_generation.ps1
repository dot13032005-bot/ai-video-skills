# EDGE-TTS VOICE GENERATION FOR THE RUNAWAY GIANT BAMBOO
# Prerequisites: edge-tts installed (pip install edge-tts)
# Ensure output directory exists: D:\ai-3d-studio\output\ep1_audio\

# Voice setting: en-US-Journeyfmale (neutral, friendly child voice)
# All dialogues are simple, energetic, suitable for children 4-10 years old

Write-Host "Starting edge-tts voice generation for Episode 1..."
Write-Host "Output directory: D:\ai-3d-studio\output\ep1_audio"

# Clear variable for tracking
$total_scenes = 12
$completed = 0

# SCENE 1: Bao morning intro
Write-Host "Generating Scene 1: Bao morning introduction..."
edge-tts --voice en-US-Journeyfmale --text "Good morning, friends! It's a beautiful day in the bamboo forest!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene1_bao_intro.mp3"

# SCENE 2: Discovery
Write-Host "Generating Scene 2: Discovery of glowing shoot..."
edge-tts --voice en-US-Journeyfmale --text "Wait... what's that? A giant glowing bamboo shoot!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene2_ao_discovery.mp3"

# SCENE 3: Chase begins
Write-Host "Generating Scene 3: Chase begins..."
edge-tts --voice en-US-Journeyfmale --text "Oh no! It's running away! After it!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene3_chase_start.mp3"

# SCENE 4: Cross stream
Write-Host "Generating Scene 4: Crossing the stream..."
edge-tts --voice en-US-Journeyfmale --text "Look! The stream! We must cross it!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene4_cross_stream.mp3"

# SCENE 5: Up hill
Write-Host "Generating Scene 5: Climbing the hill..."
edge-tts --voice en-US-Journeyfmale --text "This way! The hill is steep but we can make it!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene5_up_hill.mp3"

# SCENE 6: Navigate rocks
Write-Host "Generating Scene 6: Navigating the rocks..."
edge-tts --voice en-US-Journeyfmale --text "Acorns to mark the path! Look out for rocks!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene6_rocks.mp3"

# SCENE 7: Final approach
Write-Host "Generating Scene 7: Final approach..."
edge-tts --voice en-US-Journeyfmale --text "It's getting closer! Everyone ready!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene7_near_end.mp3"

# SCENE 8: Stops by Capy
Write-Host "Generating Scene 8: Bamboo stops by Capy..."
edge-tts --voice en-US-Journeyfmale --text "Whoa... it stopped right by Capy!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene8_stopped_by_cap.mp3"

# SCENE 9: Understanding
Write-Host "Generating Scene 9: Understanding the reason..."
edge-tts --voice en-US-Journeyfmale --text "It's looking for water and nice sun!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene9_understanding.mp3"

# SCENE 10: Picnic
Write-Host "Generating Scene 10: Picnic under the giant bamboo..."
edge-tts --voice en-US-Journeyfmale --text "What a day! Let's have a picnic under the giant bamboo!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene10_picnic.mp3"

# SCENE 11: Goodbye
Write-Host "Generating Scene 11: Goodbye..."
edge-tts --voice en-US-Journeyfmale --text "Bye friends! Come back tomorrow!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene11_goodbye.mp3"

# SCENE 12: Credits
Write-Host "Generating Scene 12: Credits announcement..."
edge-tts --voice en-US-Journeyfmale --text "The Runaway Giant Bamboo - Episode 1 complete!" --out-file "D:\ai-3d-studio\output\ep1_audio\scene12_credits.mp3"

Write-Host "Completed all $total_scenes scene voice generations!"
Write-Host "Files saved to: D:\ai-3d-studio\output\ep1_audio\"
Write-Host "Next step: Run FFmpeg concatenation script."