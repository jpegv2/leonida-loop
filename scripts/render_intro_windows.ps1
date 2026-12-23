# Run from project folder after installing Blender and adding blender.exe to PATH
New-Item -ItemType Directory -Force exports\blender_intro | Out-Null
blender -b -t 4 --python scripts\build_blender_intro.py
blender -b projects\leonida_intro.blend -a
# Optional: assemble PNG sequence into MP4 (check Blender output naming)
ffmpeg -framerate 30 -i exports\blender_intro\frame_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 exports\leonida_intro.mp4
