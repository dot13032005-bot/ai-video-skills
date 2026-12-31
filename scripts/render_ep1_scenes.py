import bpy

def setup_and_render(scene_index):
    # Reset factory settings
    bpy.ops.wm.read_factory_settings(use_empty=True)

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 640
    scene.render.resolution_y = 360
    scene.eevee.taa_samples = 4

    # Tạo mặt cỏ
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
    floor = bpy.context.active_object
    mat_floor = bpy.data.materials.new(name="FloorMat")
    mat_floor.use_nodes = True
    mat_floor.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.6, 0.1, 1)
    floor.data.materials.append(mat_floor)

    # Khối tre / thân cây đại diện
    bpy.ops.mesh.primitive_cylinder_add(radius=0.8, depth=8, location=(0, 0, 4))
    bamboo = bpy.context.active_object
    mat_bamboo = bpy.data.materials.new(name="BambooMat")
    mat_bamboo.use_nodes = True
    # Màu sắc thay đổi nhẹ theo cảnh
    r = (scene_index * 15) % 255 / 255.0
    mat_bamboo.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (r, 0.8, 0.2, 1)
    bamboo.data.materials.append(mat_bamboo)

    # Đèn chiếu sáng
    bpy.ops.object.light_add(type='SUN', location=(5, -5, 10))
    light = bpy.context.active_object
    light.data.energy = 3.0

    # Camera
    bpy.ops.object.camera_add(location=(8, -8, 5))
    cam = bpy.context.active_object
    # Hướng camera về tâm
    cam.rotation_euler = (1.15, 0.0, 0.78)
    scene.camera = cam

    # Xuất file
    path = f"D:\\ai-video-studio\\output\\ep1_scenes\\scene_{scene_index:02d}.png"
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)

for i in range(17):
    print(f"Rendering scene {i:02d}...")
    setup_and_render(i)

print("All scenes rendered successfully.")
