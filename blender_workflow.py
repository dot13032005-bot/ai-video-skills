#!/usr/bin/env python3
"""
BLENDER WORKFLOW: THE RUNAWAY GIANT BAMBOO - EPISODE 1
Description: Automated workflow for creating Episode 1 of the children's animation.
Requires: Blender 5.3.1, all rig files in D:\ai-3d-studio\assets\rigs\
"""

import bpy
import os
import subprocess
from math import radians

# ==========================================
# CONFIGURATION
# ==========================================

# Paths
ASSETS_ROOT = "D:/ai-3d-studio/assets"
RIGS_DIR = os.path.join(ASSETS_ROOT, "rigs")
OUTPUT_DIR = "D:/ai-3d-studio/output"
RENDERS_DIR = os.path.join(OUTPUT_DIR, "renders")
AUDIO_DIR = os.path.join(OUTPUT_DIR, "ep1_audio")
FINAL_OUTPUT = os.path.join(OUTPUT_DIR, "ep1_the_runaway_giant_bamboo.mp4")

# Render settings
RENDER_FPS = 24
RENDER_RES_X = 1920
RENDER_RES_Y = 1080
RENDER_FILEPATH = os.path.join(RENDERS_DIR, "scene_")

# Scene durations in frames (at 24fps)
# Total: 270 seconds = 4 min 30 sec
SCENE_DURATIONS = {
    "scene_01": 360,  # 0:00-0:15 - Morning intro
    "scene_02": 360,  # 0:15-0:30 - Discovery
    "scene_03": 720,  # 0:30-1:00 - Chase begins
    "scene_04": 720,  # 1:00-1:30 - Cross stream
    "scene_05": 720,  # 1:30-2:00 - Climb hill
    "scene_06": 720,  # 2:00-2:30 - Navigate rocks
    "scene_07": 720,  # 2:30-3:00 - Final approach
    "scene_08": 360,  # 3:00-3:30 - Stops by Capy
    "scene_09": 360,  # 3:30-3:45 - Understanding
    "scene_10": 360,  # 3:45-4:00 - Picnic
    "scene_11": 360,  # 4:00-4:15 - Goodbye
    "scene_12": 360,  # 4:15-4:30 - Credits
}

# Character rig file names
RIG_FILES = {
    "bao": "bao_rig.blend",
    "pip": "pip_rig.blend",
    "barney": "barney_rig.blend",
    "momo": "momo_rig.blend",
    "leo": "leo_rig.blend",
    "capy": "capy_rig.blend",
}

# Dialogue timing per scene (in seconds, for reference)
SCENE_DIALOGUE = {
    "scene_01": {"character": "bao", "text": "Good morning, friends! It's a beautiful day in the bamboo forest!", "duration": 15},
    "scene_02": {"character": "bao", "text": "Wait... what's that? A giant glowing bamboo shoot!", "duration": 15},
    "scene_03": {"character": "bao", "text": "Oh no! It's running away! After it!", "duration": 30},
    "scene_04": {"character": "bao", "text": "Look! The stream! We must cross it!", "duration": 30},
    "scene_05": {"character": "bao", "text": "This way! The hill is steep but we can make it!", "duration": 30},
    "scene_06": {"character": "pip", "text": "Acorns to mark the path! Look out for rocks!", "duration": 30},
    "scene_07": {"character": "bao", "text": "It's getting closer! Everyone ready!", "duration": 30},
    "scene_08": {"character": "bao", "text": "Whoa... it stopped right by Capy!", "duration": 30},
    "scene_09": {"character": "leo", "text": "It's looking for water and nice sun!", "duration": 15},
    "scene_10": {"character": "bao", "text": "What a day! Let's have a picnic under the giant bamboo!", "duration": 15},
    "scene_11": {"character": "bao", "text": "Bye friends! Come back tomorrow!", "duration": 15},
    "scene_12": None,  # Credits - no dialogue
}

# ==========================================
# MAIN WORKFLOW
# ==========================================

def setup_scene():
    """Initialize Blender scene with proper settings."""
    # Clear default scene
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

    # Set render properties
    bpy.context.scene.render.fps = RENDER_FPS
    bpy.context.scene.render.fps_base = 1
    bpy.context.scene.render.resolution_x = RENDER_RES_X
    bpy.context.scene.render.resolution_y = RENDER_RES_Y
    bpy.context.scene.render.resolution_percentage = 100
    bpy.context.scene.render.image_settings.file_format = 'FFMPEG'
    bpy.context.scene.render.ffmpeg.codec = 'H264'
    bpy.context.scene.render.ffmpeg.constant_rate_factor = 'QUALITY'
    bpy.context.scene.render.ffmpeg.audio_codec = 'AAC'
    bpy.context.scene.render.filepath = RENDER_FILEPATH

    # Create a simple ground plane
    bpy.ops.mesh.primitive_plane_add(size=500, enter_editmode=False, align='WORLD', location=(0, 0, 0))
    ground = bpy.context.active_object
    ground.name = "Ground"
    ground.scale = (5, 5, 1)

    # Add simple material for ground
    ground_material = bpy.data.materials.new(name="GroundMaterial")
    ground_material.node_tree.nodes['Principled BSDF'].input_color_color = (0.1, 0.8, 0.1, 1)  # Green grass
    ground.data.materials.append(ground_material)

    print("Scene setup complete")


def load_rig(character_name, rig_file):
    """Load a character rig from .blend file."""
    rig_path = os.path.join(RIGS_DIR, rig_file)

    if not os.path.exists(rig_path):
        print(f"Warning: Rig file not found: {rig_path}")
        return None

    # Link the rig from the .blend file
    with bpy.data.libraries.load(rig_path, link=True) as (data_from, data_to):
        for obj_name in data_from.objects:
            if rig_file.replace(".blend", "") in obj_name.lower():
                data_to.objects.append(obj_name)

    if not data_to.objects:
        print(f"No objects linked from {rig_path}")
        return None

    # Link to scene
    rig_object = data_to.objects[0]
    bpy.context.collection.objects.link(rig_object)

    # Set as active object
    bpy.ops.object.select_all(action='DESELECT')
    rig_object.select_set(True)
    bpy.context.view_layer.objects.active = rig_object

    print(f"Loaded rig for {character_name}: {rig_object.name}")
    return rig_object


def pose_animation(rig_object, character_name, scene_number, frame_start):
    """Apply pose animation based on character and scene."""
    # Get the armature
    if rig_object.type != 'ARMATURE':
        print(f"Expected armature for {character_name}, got {rig_object.type}")
        return

    armature = rig_object
    pose_bones = armature.pose.bones

    # Define animation keys per scene
    # These are simplified - real implementation would have full animation curves

    if scene_number == 1:  # Scene 1: Morning intro
        # Bao stretches, yawns
        if character_name == "bao":
            # Keyframe at frame 0
            bone = pose_bones["spine"]
            bone.location = (0, 0, 0)
            bone.keyframe_insert(data_path="location", frame=frame_start)

            # Keyframe at frame 30 - stretch up
            bone.location = (0, 0, 0.2)
            bone.keyframe_insert(data_path="location", frame=frame_start + 30)

            # Jaw opens for yawn
            if "jaw" in pose_bones:
                pose_bones["jaw"].rotation_euler = (radians(30), 0, 0)
                pose_bones["jaw"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 15)

    elif scene_number == 2:  # Scene 2: Discovery
        if character_name == "bao":
            # Look up at the glowing shoot
            if "head" in pose_bones:
                pose_bones["head"].rotation_euler = (radians(45), 0, 0)
                pose_bones["head"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 20)
            if "eye" in pose_bones:
                pose_bones["eye"].keyframe_insert(data_path="rotation", frame=frame_start + 20)

    elif scene_number == 3:  # Scene 3: Chase begins
        if character_name == "bao":
            # Run animation - legs pumping
            if "leg_r" in pose_bones:
                pose_bones["leg_r"].location.z = -0.1
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 10)
                pose_bones["leg_r"].location.z = 0
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 20)
            if "leg_l" in pose_bones:
                pose_bones["leg_l"].location.z = -0.1
                pose_bones["leg_l"].keyframe_insert(data_path="location", frame=frame_start + 15)
                pose_bones["leg_l"].location.z = 0
                pose_bones["leg_l"].keyframe_insert(data_path="location", frame=frame_start + 25)

    elif scene_number == 4:  # Scene 4: Cross stream
        if character_name == "momo":
            # Momo leaping across
            if "leg_r" in pose_bones:
                pose_bones["leg_r"].location.z = 0.3
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 20)
                pose_bones["leg_r"].location.z = 0
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 30)
        elif character_name == "barney":
            # Barney swinging on vine
            if "arm_l" in pose_bones:
                pose_bones["arm_l"].location.x = 0.5
                pose_bones["arm_l"].keyframe_insert(data_path="location", frame=frame_start + 15)
                pose_bones["arm_l"].location.x = 0
                pose_bones["arm_l"].keyframe_insert(data_path="location", frame=frame_start + 30)

    elif scene_number == 5:  # Scene 5: Climb hill
        if character_name == "leo":
            # Leo roaring
            if "neck_1" in pose_bones:
                pose_bones["neck_1"].rotation_euler = (radians(20), 0, 0)
                pose_bones["neck_1"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 10)
                pose_bones["neck_1"].rotation_euler = (0, 0, 0)
                pose_bones["neck_1"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 20)
        elif character_name == "pip":
            # Pip scrambling up
            if "leg_r" in pose_bones:
                pose_bones["leg_r"].location.z = -0.2
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 10)
                pose_bones["leg_r"].location.z = 0
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 20)

    elif scene_number == 6:  # Scene 6: Navigate rocks
        if character_name == "pip":
            # Pip throwing acorns
            if "arm_r" in pose_bones:
                pose_bones["arm_r"].location.z = 0.3
                pose_bones["arm_r"].keyframe_insert(data_path="location", frame=frame_start + 15)
                pose_bones["arm_r"].location.z = 0
                pose_bones["arm_r"].keyframe_insert(data_path="location", frame=frame_start + 25)
        elif character_name == "capy":
            # Capy careful stepping
            if "leg_r" in pose_bones:
                pose_bones["leg_r"].location.z = -0.05
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 5)
                pose_bones["leg_r"].location.z = 0
                pose_bones["leg_r"].keyframe_insert(data_path="location", frame=frame_start + 10)

    elif scene_number == 7:  # Scene 7: Final approach
        if character_name == "leo":
            # Leo preparing to roar
            if "head" in pose_bones:
                pose_bones["head"].rotation_euler = (radians(30), 0, 0)
                pose_bones["head"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 5)
                pose_bones["head"].rotation_euler = (0, 0, 0)
                pose_bones["head"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 10)
        elif character_name == "bao":
            # Bao leading the charge
            if "spine" in pose_bones:
                pose_bones["spine"].location.z = 0.1
                pose_bones["spine"].keyframe_insert(data_path="location", frame=frame_start + 5)
                pose_bones["spine"].location.z = 0
                pose_bones["spine"].keyframe_insert(data_path="location", frame=frame_start + 15)

    elif scene_number == 8:  # Scene 8: Stops by Capy
        if character_name == "capy":
            # Capy wakes up, sits up
            if "spine" in pose_bones:
                pose_bones["spine"].location.z = 0.2
                pose_bones["spine"].keyframe_insert(data_path="location", frame=frame_start + 10)
                pose_bones["spine"].location.z = 0
                pose_bones["spine"].keyframe_insert(data_path="location", frame=frame_start + 20)
        elif character_name == "momo":
            # Momo laughing
            if "mouth" in pose_bones:
                pose_bones["mouth"].keyframe_insert(data_path="rotation", frame=frame_start + 15)

    elif scene_number == 9:  # Scene 9: Understanding
        if character_name == "leo":
            # Nodding in agreement
            if "head" in pose_bones:
                pose_bones["head"].rotation_euler = (radians(-20), 0, 0)
                pose_bones["head"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 10)
                pose_bones["head"].rotation_euler = (0, 0, 0)
                pose_bones["head"].keyframe_insert(data_path="rotation_euler", frame=frame_start + 20)

    elif scene_number == 10:  # Scene 10: Picnic
        if character_name == "all":
            # All sitting in a circle - simplified
            # Each character does a simple "relax" pose
            pass  # Full implementation would have complex sitting animations

    elif scene_number == 11:  # Scene 11: Goodbye
        if character_name == "bao":
            # Wave goodbye
            if "arm_r" in pose_bones:
                pose_bones["arm_r"].location.y = 0.5
                pose_bones["arm_r"].keyframe_insert(data_path="location", frame=frame_start + 5)
                pose_bones["arm_r"].location.y = 0
                pose_bones["arm_r"].keyframe_insert(data_path="location", frame=frame_start + 15)

    print(f"Applied pose animation for {character_name}, scene {scene_number}")


def render_scene(scene_name, duration_frames, frame_offset=0):
    """Render a single scene."""
    scene_path = os.path.join(RENDERS_DIR, f"{scene_name}.mp4")

    bpy.context.scene.render.filepath = scene_path
    bpy.context.scene.frame_start = frame_offset + 1
    bpy.context.scene.frame_end = frame_offset + duration_frames

    print(f"Rendering {scene_name}: frames {bpy.context.scene.frame_start} to {bpy.context.scene.frame_end}")
    print(f"Output: {scene_path}")

    # Render the animation
    try:
        bpy.ops.render.render(animation=True)
        print(f"Successfully rendered {scene_name}")
        return True
    except Exception as e:
        print(f"Error rendering {scene_name}: {e}")
        return False


def main():
    """Main entry point for the workflow."""
    print("=" * 60)
    print("THE RUNAWAY GIANT BAMBOO - EPISODE 1")
    print("Blender 5.3.1 Automated Workflow")
    print("=" * 60)

    # Create directories
    os.makedirs(RENDERS_DIR, exist_ok=True)
    os.makedirs(AUDIO_DIR, exist_ok=True)
    print(f"Created directories:\n  Renders: {RENDERS_DIR}\n  Audio: {AUDIO_DIR}")

    # Setup scene
    setup_scene()

    # Total frame counter
    total_frame = 0

    # Process each scene
    scene_order = list(SCENE_DURATIONS.keys())

    for i, scene_name in enumerate(scene_order):
        print(f"\n--- Processing {scene_name} ---")

        # Get duration and character
        duration = SCENE_DURATIONS[scene_name]
        scene_num = i + 1

        # Determine character for this scene
        character = SCENE_DIALOGUE[scene_name]["character"] if SCENE_DIALOGUE[scene_name] else "all"

        # Load relevant rig(s)
        if character != "all" and character in RIG_FILES:
            rig_obj = load_rig(character, RIG_FILES[character])
            if rig_obj:
                # Apply animation
                pose_animation(rig_obj, character, scene_num, total_frame + 1)

        # Render scene
        success = render_scene(scene_name, duration, total_frame)

        if not success:
            print(f"WARNING: {scene_name} render may have issues")

        # Update frame counter
        total_frame += duration

        print(f"Completed {scene_name} (frames {total_frame - duration} to {total_frame})")

    print(f"\n{'=' * 60}")
    print(f"ALL {len(scene_order)} SCENES RENDERED")
    print(f"Total duration: {total_frame / RENDER_FPS:.1f} seconds ({total_frame / 60:.1f} minutes)")
    print(f"Output location: {RENDERS_DIR}")
    print(f"{'=' * 60}")

    # Post-render: FFmpeg concatenation
    print("\nPost-render: Running FFmpeg concatenation...")
    try:
        result = subprocess.run(
            ["cmd", "/c", "ffmpeg_concat.bat"],
            cwd="D:/ai-video-studio",
            capture_output=True,
            text=True,
            timeout=300
        )
        print("FFmpeg output:")
        print(result.stdout)
        if result.stderr:
            print("FFmpeg errors:")
            print(result.stderr)
    except Exception as e:
        print(f"Could not run FFmpeg concatenation: {e}")
        print("\nManual FFmpeg command:")
        print(f'ffmpeg -y -f concat -safe 0 -i "D:/ai-3d-studio/output/renders/concat_list.txt" -c copy "D:/ai-3d-studio/output/ep1_the_runaway_giant_bamboo.mp4"')

    print("\nWorkflow complete!")


if __name__ == "__main__":
    main()