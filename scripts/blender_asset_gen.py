import bpy
import os

def generate_energy_core():
    # Clear existing objects
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

    # Create a simple low-poly 3D crystal/core geometry
    bpy.ops.mesh.primitive_icosahedron_add(radius=1, enter_editmode=False, align='WORLD', location=(0, 0, 1))
    core = bpy.context.active_object
    core.name = "EnergyCore3D"

    # Add a glowing material
    mat = bpy.data.materials.new(name="NeonBlueGlow")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (0.0, 0.8, 1.0, 1.0)
        # For Blender 4.0+, emission is a separate input. For older, it might be Emission color
        if 'Emission Color' in bsdf.inputs:
            bsdf.inputs['Emission Color'].default_value = (0.0, 0.4, 0.8, 1.0)
            bsdf.inputs['Emission Strength'].default_value = 5.0
        elif 'Emission' in bsdf.inputs:
            bsdf.inputs['Emission'].default_value = (0.0, 0.4, 0.8, 1.0)
            bsdf.inputs['Emission Strength'].default_value = 5.0

    core.data.materials.append(mat)

    # Export as GLB (GLTF binaries are standard for Godot 4)
    export_path = os.path.join(os.path.dirname(__file__), "..", "assets", "energy_core.glb")
    bpy.ops.export_scene.gltf(filepath=export_path, export_format='GLB')
    print(f"3D Asset generated and exported to {export_path}")

if __name__ == "__main__":
    generate_energy_core()
