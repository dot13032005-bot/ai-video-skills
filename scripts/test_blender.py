import bpy
import mathutils
import os

# Reset to empty scene
bpy.ops.wm.read_factory_settings(use_empty=True)

# Create floor plane
bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))
floor = bpy.context.active_object
floor.name = "Floor"

# Create orange sphere
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 1))
sphere = bpy.context.active_object
sphere.name = "OrangeSphere"
# Material for sphere
mat = bpy.data.materials.new(name="OrangeMat")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.5, 0.0, 1)  # orange RGBA
if sphere.data.materials:
    sphere.data.materials[0] = mat
else:
    sphere.data.materials.append(mat)

# Add point light
bpy.ops.object.light_add(type='POINT', location=(5, 5, 5))
light = bpy.context.active_object
light.data.energy = 1000

# Add camera
bpy.ops.object.camera_add(location=(5, -5, 3))
cam = bpy.context.active_object
cam.name = "Camera"
# Point camera at sphere
direction = sphere.location - cam.location
rot_quat = direction.to_track_quat('-Z', 'Y')
cam.rotation_euler = rot_quat.to_euler()

bpy.context.scene.camera = cam

# Render settings
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 640
scene.render.resolution_y = 360
scene.eevee.taa_samples = 8

# Output path
output_path = r"D:\ai-video-studio\output\test_blender.png"
scene.render.filepath = output_path

# Render and write image
bpy.ops.render.render(write_still=True)
