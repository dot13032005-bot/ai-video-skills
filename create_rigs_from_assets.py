#!/usr/bin/env python3
"""
CREATE RIGS FROM ASSETS: Blender script to generate basic armature rigs
from existing PNG assets in D:\ai-3d-studio\assets\
This script:
1. Creates necessary directory structure
2. Loads PNG images as planes with armatures
3. Sets up basic poseable rigs for all 6 characters
4. Tests Scene 1 rendering
"""

import bpy
import os
import subprocess
from math import radians

# ==========================================
# CONFIGURATION
# ==========================================

# Paths - will be created if they don't exist
BASE_DIR = "D:/ai-3d-studio"
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
RENDERS_DIR = os.path.join(OUTPUT_DIR, "renders")
AUDIO_DIR = os.path.join(OUTPUT_DIR, "ep1_audio")

# Character configuration - PNG filenames expected in assets\chars\
CHARACTERS = [
    {"name": "bao", "png": "bao.png", "description": "Panda bear"},
    {"name": "pip", "png": "pip.png", "description": "Red squirrel"},
    {"name": "barney", "png": "barney.png", "description": " Orangutan"},
    {"name": "momo", "png": "momo.png", "description": "Monkey"},
    {"name": "leo", "png": "leo.png", "description": "Lion"},
    {"name": "capy", "png": "capy.png", "description": "Capybara"},
]

# Scene 1 settings
SCENE1_DURATION = 360  # 15 seconds at 24fps
SCENE1_CHARACTER = "bao"  # Focus on Bao for first test

# ==========================================
# DIRECTORY SETUP
# ==========================================

def ensure_directories():
    """Create all necessary directories if they don't exist."""
    dirs_to_create = [
        BASE_DIR,
        ASSETS_DIR,
        os.path.join(ASSETS_DIR, "chars"),  # PNG assets go here
        RENDERS_DIR,
        AUDIO_DIR,
        os.path.join(BASE_DIR, "output"),
    ]

    for d in dirs_to_create:
        if not os.path.exists(d):
            os.makedirs(d, exist_ok=True)
            print(f"Created directory: {d}")
        else:
            print(f"Directory already exists: {d}")

ensure_directories()

# ==========================================
# ASSET LOADING
# ==========================================

def find_asset_path(filename, search_dirs=None):
    """Find an asset file in the directory tree."""
    if search_dirs is None:
        search_dirs = [ASSETS_DIR]

    for search_dir in search_dirs:
        for root, dirs, files in os.walk(search_dir):
            if filename in files:
                return os.path.join(root, filename)

    # Also check common extensions
    for search_dir in search_dirs:
        for ext in [".png", ".jpg", ".jpeg", ".PNG", ".JPG"]:
            target = filename + ext
            for root, dirs, files in os.walk(search_dir):
                if target in files:
                    return os.path.join(root, target)

    return None

# ==========================================
# RIG CREATION FROM PNG
# ==========================================

def create_basic_rig(character_name, png_path, armature_name=None):
    """
    Create a basic armature rig from a PNG image.
    This is a simplified rig suitable for testing pose animations.
    """
    print(f"\nCreating rig for {character_name}...")

    # Import the PNG as an image plane
    bpy.ops.object.select_all(action='DESELECT')

    # Create a plane for the character image
    bpy.ops.mesh.primitive_plane_add(
        enter_editmode=False, align='WORLD',
        location=(0, 0, 0), rotation=(0, 0, 0)
    )
    char_plane = bpy.context.active_object
    char_plane.name = f"{character_name}_plane"

    # Load the image
    if os.path.exists(png_path):
        img = bpy.data.images.load(png_path)
        # Create material with the image
        mat_name = f"{character_name}_mat"
        if mat_name not in bpy.data.materials:
            mat = bpy.data.materials.new(name=mat_name)
        else:
            mat = bpy.data.materials[mat_name]

        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links

        # Find Principled BSDF
        bsdf = nodes.get('Principled BSDF')
        if bsdf:
            # Set the base color to the image
            tex_coord = nodes.get('Texture Coordinate')
            if tex_coord:
                # Add Image Texture node
                tex_node = nodes.get('Image Texture')
                if tex_node is None:
                    tex_node = nodes.new('ShaderNodeTexImage')
                    tex_node.name = "ImageTexture"

                tex_node.image = img

                # Link Image Texture to Base Color
                links.new(tex_node.outputs['Color'], bsdf.inputs['Base Color'])

            mat.blend_method = 'CLIP'
            mat.shadow_method = 'HASH'

        char_plane.data.materials.append(mat)
    else:
        print(f"WARNING: PNG not found at {png_path}")
        # Use a default purple-ish material if image not found
        mat = bpy.data.materials.new(name=f"{character_name}_default_mat")
        mat.diffuse_color = (0.8, 0.5, 0.8, 1)  # Purple
        char_plane.data.materials.append(mat)

    # Set smooth shading
    char_plane.shade_smooth()

    # Create Armature (bone structure)
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.object.armature_add(
        enter_editmode=True, location=(0, 0, 0)
    )
    armature = bpy.context.active_object
    armature.name = f"{character_name}_rig"

    # Get armature bones
    armature_data = armature.data

    # Add basic bones for a simple character rig
    bones_data = [
        ("root", (0, 0, 0)),           # Hip/root bone
        ("spine", (0, 0, 1)),          # Spine
        ("head", (0, 0, 2)),           # Head
        ("left_arm", (-1, 0, 1)),      # Left arm
        ("right_arm", (1, 0, 1)),      # Right arm
        ("left_leg", (-0.5, 0, -1)),   # Left leg
        ("right_leg", (0.5, 0, -1)),   # Right leg
    ]

    # Clear default bone
    if armature_data.bones:
        for bone in armature_data.bones:
            armature_data.bones.remove(bone)

    # Create bones
    bone_objects = {}
    for bone_name, rel_pos in bones_data:
        bone = armature_data.bones.new(bone_name)
        # Position bone - use head/tail to make it visible
        bone.head = (0, 0, 0)
        bone.tail = (rel_pos[0] * 0.5, rel_pos[1] * 0.5, rel_pos[2] * 0.5)
        bone_objects[bone_name] = bone

    # Parent plane to armature
    bpy.ops.object.select_all(action='DESELECT')
    char_plane.select_set(True)
    armature.select_set(True)
    bpy.context.view_layer.objects.active = armature
    bpy.ops.object.parent_set(type='ARMATURE_AUTO', keep_transform=False)

    # Add simple IK/FK control
    # Add an Empty as control object
    bpy.ops.object.empty_add(
        type='SPHERE', align='WORLD', location=(0, 0, 2),
        radius=0.2
    )
    control = bpy.context.active_object
    control.name = f"{character_name}_control"

    # Parent control to root bone
    bpy.ops.object.select_all(action='DESELECT')
    control.select_set(True)
    armature.select_set(True)
    bpy.ops.object.parent_set(type='ARMATURE_VERTEX_GROUPS', keep_transform=True)

    # Add constraints for basic posing
    # Spine rotation constraint
    if "spine" in bone_objects:
        spine_bone = bone_objects["spine"]
        spine_bone.rotation_mode = 'XYZ'

        # Add a copy location constraint to follow the control
        constraint = spine_bone.constraints.new(type='COPY_LOCATION')
        constraint.target = control
        constraint.subtarget = "root"
        constraint.owner_space = 'LOCAL'
        constraint.mix = 0.5

    # Head constraint - follow control with some offset
    if "head" in bone_objects:
        head_bone = bone_objects["head"]
        head_bone.rotation_mode = 'XYZ'

        constraint = head_bone.constraints.new(type='COPY_LOCATION')
        constraint.target = control
        constraint.subtarget = "root"
        constraint.owner_space = 'LOCAL'
        constraint.mix = 0.3

        # Add rotation constraint for head turning
        constraint_rot = head_bone.constraints.new(type='COPY_ROTATION')
        constraint_rot.target = control
        constraint_rot.subtarget = "root"
        constraint_rot.owner_space = 'LOCAL'
        constraint_rot.mix = 0.4

    # Arm constraints
    if "left_arm" in bone_objects:
        left_arm = bone_objects["left_arm"]
        left_arm.rotation_mode = 'XYZ'

        constraint = left_arm.constraints.new(type='COPY_ROTATION')
        constraint.target = control
        constraint.subtarget = "root"
        constraint.owner_space = 'LOCAL'
        constraint.mix = 0.2

    if "right_arm" in bone_objects:
        right_arm = bone_objects["right_arm"]
        right_arm.rotation_mode = 'XYZ'

        constraint = right_arm.constraints.new(type='COPY_ROTATION')
        constraint.target = control
        constraint.subtarget = "root"
        constraint.owner_space = 'LOCAL'
        constraint.mix = 0.2

    # Leg constraints
    if "left_leg" in bone_objects:
        left_leg = bone_objects["left_leg"]
        left_leg.rotation_mode = 'XYZ'

        constraint = left_leg.constraints.new(type='COPY_ROTATION')
        constraint.target = control
        constraint.subtarget = "root"
        constraint.owner_space = 'LOCAL'
        constraint.mix = 0.2

    if "right_leg" in bone_objects:
        right_leg = bone_objects["right_leg"]
        right_leg.rotation_mode = 'XYZ'

        constraint = right_leg.constraints.new(type='COPY_ROTATION')
        constraint.target = control
        constraint.subtarget = "root"
        constraint.owner_space = 'LOCAL'
        constraint.mix = 0.2

    # Add some keyframe animation for testing
    # Set the control object location keyframes
    frame_start = 1
    frame_end = SCENE1_DURATION

    # Set control at frame 1 (starting pose)
    control.keyframe_insert(data_path="location", frame=frame_start)
    control.keyframe_insert(data_path="location", frame=frame_end)

    # Set control at frame 30 (for test animation - Bao stretches)
    if character_name == "bao":
        control.location = (0, 0, 0.5)
        control.keyframe_insert(data_path="location", frame=30)
        control.location = (0, 0, 0)
        control.keyframe_insert(data_path="location", frame=60)

    print(f"  Rig created for {character_name}")
    print(f"  - Armature: {armature.name}")
    print(f"  - Control: {control.name}")
    print(f"  - Plane: {char_plane.name}")
    print(f"  - PNG path: {png_path}")

    return armature, control, char_plane


def setup_scene_lighting():
    """Set up basic lighting for the scene."""
    # Clear existing lights
    for obj in bpy.context.scene.objects:
        if obj.type == 'LIGHT':
            bpy.context.scene.objects.unlink(obj)

    # Add Key Light (main)
    bpy.ops.object.light_add(type='SUN', align='VIEW', location=(5, 5, 5))
    key_light = bpy.context.active_object
    key_light.name = "KeyLight"
    key_light.data.energy = 5.0
    key_light.data.color = (1, 0.95, 0.8)  # Warm sunlight

    # Add Fill Light
    bpy.ops.object.light_add(type='SUN', align='VIEW', location=(-5, -5, -5))
    fill_light = bpy.context.active_object
    fill_light.name = "FillLight"
    fill_light.data.energy = 1.5
    fill_light.data.color = (0.8, 0.85, 0.9)

    # Add Ambient Occlusion background
    world = bpy.data.worlds.new("BambooWorld")
    bpy.context.scene.world = world
    world.node_tree.nodes['Background'].input[0].default_value = (0.95, 0.95, 0.98, 1)  # Light blue sky
    world.node_tree.nodes['Background'].input[1].default_value = 0.4

    # Set world as sky
    if bpy.context.scene.world_settings:
        bpy.context.scene.world_settings.horizon_color = (0.8, 0.9, 1)
        bpy.context.scene.world_settings.environment_color = (0.9, 0.95, 1)

    print("Lighting setup complete")


def test_scene1_animation():
    """Test animating Scene 1: Bao morning introduction."""
    print("\n" + "="*60)
    print("TESTING SCENE 1: Bao Morning Introduction")
    print("="*60)

    # Create Bao rig from PNG
    bao_png = find_asset_path("bao.png")
    print(f"Looking for Bao PNG: {bao_png}")

    if bao_png:
        armature, control, plane = create_basic_rig("bao", bao_png)
    else:
        # Create rig without PNG (just the armature structure)
        print("PNG not found, creating rig structure only...")
        armature, control, plane = create_basic_rig("bao", None)

    # Set up scene lighting
    setup_scene_lighting()

    # Set camera
    bpy.ops.object.camera_add(location=(0, -10, 2))
    camera = bpy.context.active_object
    camera.name = "MainCamera"

    # Track to constraint to follow the control
    cam_constraint = camera.constraints.new(type='TRACK_TO')
    cam_constraint.target = control
    cam_constraint.track_axis = 'TRACK_NEGATIVE_Z'
    cam_constraint.up_axis = 'UP_Y'

    # Set camera as active
    bpy.context.scene.camera = camera

    # Set render settings
    bpy.context.scene.render.fps = 24
    bpy.context.scene.render.resolution_x = 1920
    bpy.context.scene.render.resolution_y = 1080
    bpy.context.scene.render.image_settings.file_format = 'FFMPEG'
    bpy.context.scene.render.ffmpeg.codec = 'H264'
    bpy.context.scene.render.ffmpeg.constant_rate_factor = 'QUALITY'
    bpy.context.scene.render.ffmpeg.audio_codec = 'NONE'  # No audio in test

    # Output path
    output_path = os.path.join(RENDERS_DIR, "scene_01_test.mp4")
    bpy.context.scene.render.filepath = output_path

    # Set frame range for Scene 1 (15 seconds = 360 frames at 24fps)
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = SCENE1_DURATION

    # Animate Bao stretching (frames 1-60)
    print("\nAnimating Bao stretch...")
    for frame in range(1, 61):
        bpy.context.scene.frame_set(frame)

        if frame <= 30:
            # Bao stretches up
            if "spine" in armature.pose.bones:
                armature.pose.bones["spine"].location.z = 0.05 * (frame / 30)
                armature.pose.bones["spine"].keyframe_insert(data_path="location", frame=frame)
            if "head" in armature.pose.bones:
                armature.pose.bones["head"].rotation_euler.x = radians(15) * (frame / 30)
                armature.pose.bones["head"].keyframe_insert(data_path="rotation_euler", frame=frame)

        elif frame <= 60:
            # Bao returns to normal
            if "spine" in armature.pose.bones:
                armature.pose.bones["spine"].location.z = 0.05 * (60 - frame) / 30
                armature.pose.bones["spine"].keyframe_insert(data_path="location", frame=frame)
            if "head" in armature.pose.bones:
                armature.pose.bones["head"].rotation_euler.x = radians(15) * (60 - frame) / 30
                armature.pose.bones["head"].keyframe_insert(data_path="rotation_euler", frame=frame)

    # Also animate the control object for camera movement
    for frame in [1, 120, 360]:
        bpy.context.scene.frame_set(frame)
        # Camera moves slightly closer over time
        t = (frame - 1) / (SCENE1_DURATION - 1)
        new_z = 10 - 2 * t  # From z=10 to z=8
        control.location = (0, -10 + 0 * t, 2)  # Keep y, adjust z slightly
        control.keyframe_insert(data_path="location", frame=frame)

    # Add some rotation keyframes for variety
    for frame in [1, 180, 360]:
        bpy.context.scene.frame_set(frame)
        if frame == 1:
            control.rotation_euler.z = 0
        elif frame == 180:
            control.rotation_euler.z = radians(5)  # Slight tilt
        else:
            control.rotation_euler.z = 0
        control.keyframe_insert(data_path="rotation_euler", frame=frame)

    # Render the animation
    print(f"\nRendering Scene 1 to: {output_path}")
    try:
        bpy.ops.render.render(animation=True)
        print("✓ Scene 1 rendered successfully!")

        # Verify output file
        if os.path.exists(output_path):
            file_size = os.path.getsize(output_path)
            print(f"  File size: {file_size:,} bytes")
            print(f"  File modified: {os.path.getmtime(output_path)}")
        else:
            print("  WARNING: Output file not found after render")

    except Exception as e:
        print(f"✗ Error during render: {e}")
        import traceback
        traceback.print_exc()

    return output_path


def main():
    """Main entry point."""
    print("="*60)
    print("BLENDER RIG CREATION FROM ASSETS")
    print("The Runaway Giant Bamboo - Episode 1")
    print("="*60)

    # Step 1: Ensure directories exist
    print("\n[1/5] Setting up directory structure...")
    ensure_directories()

    # Step 2: Check for PNG assets
    print("\n[2/5] Checking for character PNG assets...")
    png_found = 0
    png_missing = 0
    for char in CHARACTERS:
        path = find_asset_path(char["png"])
        if path:
            print(f"  ✓ {char['name']}: {path}")
            png_found += 1
        else:
            print(f"  ✗ {char['name']}: Not found (will create basic rig)")
            png_missing += 1
    print(f"  Total: {png_found} found, {png_missing} missing")

    # Step 3: Create rigs
    print("\n[3/5] Creating basic armature rigs...")
    rigs_created = []
    for char in CHARACTERS:
        png_path = find_asset_path(char["png"])
        armature, control, plane = create_basic_rig(char["name"], png_path)
        rigs_created.append((char["name"], armature, control, plane))
    print(f"  Created {len(rigs_created)} rigs")

    # Step 4: Set up scene lighting and camera
    print("\n[4/5] Setting up lighting and camera...")
    setup_scene_lighting()

    # Step 5: Test Scene 1
    print("\n[5/5] Testing Scene 1 animation render...")
    output_file = test_scene1_animation()

    print("\n" + "="*60)
    print("WORKFLOW COMPLETE")
    print("="*60)
    print(f"\nRender output: {output_file}")
    print("\nNext steps:")
    print("  1. Check the rendered scene_01_test.mp4")
    print("  2. Create rigs for remaining characters (Pip, Barney, Momo, Leo, Capy)")
    print("  3. Animate and render all 12 scenes")
    print("  4. Run FFmpeg concatenation to create final video")
    print("="*60)


if __name__ == "__main__":
    main()