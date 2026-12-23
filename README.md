# Leonida Loop — production workflow

A fan-content production toolkit focused on original motion graphics and repeatable short-form editing, rather than automatic posting. It was developed as an AI-assisted prototype for a video channel.

## What's included

- Editable Blender intro generator
- PowerShell scripts for rendering the intro and assembling a 12-second vertical slideshow with FFmpeg
- Weekly production schedule and publishing approval checklist

## Run on Windows

Install Blender and FFmpeg from their official sites, and put their command-line executables on PATH. From a fresh project directory:

```powershell
New-Item -ItemType Directory -Force projects, exports, assets | Out-Null
.\scripts\render_intro_windows.ps1
```

The Blender builder starts from a fresh scene and deletes existing scene objects; the script runs Blender in background mode. It saves an editable intro scene. Test your Blender version before rendering. To assemble a slideshow, provide four original or appropriately licensed stills named `assets/slide_01.png` through `assets/slide_04.png`, then run `.\scripts\build_short_windows.ps1`.

## Publication safeguards

No game footage, logos, official artwork, soundtrack, release-date claims, or third-party assets are included in this public repository. Fan content is unofficial and not affiliated with the game publisher. Verify facts and asset rights, review the export, and publish manually. The workflow is a prototype, not an automated publishing integration.
