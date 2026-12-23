# Run inside Blender: blender -b -t 4 --python scripts/build_blender_intro.py
import bpy, math, os
from mathutils import Vector
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
s=bpy.context.scene; s.render.engine='BLENDER_EEVEE_NEXT'; s.render.resolution_x=1080; s.render.resolution_y=1920; s.render.resolution_percentage=100; s.render.fps=30; s.frame_end=90
s.world.color=(0.015,0.012,0.03)
def mat(name,color,metal=0):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True; p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Metallic'].default_value=metal;return m
pink=mat('Neon pink',(.9,.02,.22),.4); orange=mat('Sunset orange',(1,.23,.06),.3);dark=mat('Midnight',(.015,.012,.04))
def text_obj(content,y,size,material):
 cu=bpy.data.curves.new(content,'FONT');cu.body=content;cu.align_x='CENTER';cu.size=size;cu.extrude=.025;cu.bevel_depth=.005;ob=bpy.data.objects.new(content,cu);s.collection.objects.link(ob);ob.location=(0,y,0);ob.data.materials.append(material);return ob
a=text_obj('LEONIDA',.6,.68,pink);b=text_obj('LOOP',-.25,.86,orange)
for ob in (a,b):
 ob.scale=(.01,.01,.01);ob.keyframe_insert(data_path='scale',frame=1);ob.scale=(1,1,1);ob.keyframe_insert(data_path='scale',frame=25)
for ob in (a,b):
 for fc in ob.animation_data.action.fcurves:
  for k in fc.keyframe_points:k.interpolation='BEZIER'
bpy.ops.object.camera_add(location=(0,0,9));cam=bpy.context.object;cam.rotation_euler=(0,0,0);s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=6.2
bpy.ops.object.light_add(type='AREA',location=(0,1,4));bpy.context.object.data.energy=1800;bpy.context.object.data.shape='DISK';bpy.context.object.data.size=6
s.render.image_settings.file_format='PNG';s.render.filepath=os.path.abspath('exports/blender_intro/frame_');bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('projects/leonida_intro.blend'))
print('Saved editable Blender scene. Render frames with: blender -b projects/leonida_intro.blend -a')
