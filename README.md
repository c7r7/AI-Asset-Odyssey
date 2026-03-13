# AI Asset Odyssey

Welcome to the **AI Asset Odyssey**! This is a prototype project designed to demonstrate the integration of 2D and 3D digital media tools (Godot, Blender, GIMP, Krita, Libresprite) within an AI-assisted development workflow.

## 🚀 Project Overview

The repository is structured to separate code, 2D art assets, and 3D generation scripts.

### 🎮 Godot 4.2 Engine
This project contains a functional Godot 4 initialization file (`project.godot`) and core GDScript mechanics (`scripts/Player.gd`) for a basic 2D platforming character. 

### 🎨 2D Digital Media (Libresprite, Krita, GIMP)
In the `assets/` folder, you will find 2D pixel art assets that are typical of what a digital media specialist would produce using tools like **Libresprite** or **Krita**. These assets include:
*   `player_sprite.png`: A 16-bit futuristic robot character.
*   `energy_crystal.png`: A glowing collectible item.
*   `cyberpunk_city_bg.png`: A seamless parallax background scene.

### 🧊 3D Digital Media (Blender)
In the `scripts/blender_asset_gen.py` file, you will find a complete Python script designed to be run within **Blender**. 
*   **What it does:** It programmatically generates a 3D low-poly glowing "Energy Core" geomatry, applies a procedural neon emission material, and automatically exports it as a `.glb` (GLTF binary) file directly into the Godot `assets/` folder.
*   **How to test:** Open Blender, go to the Scripting workspace, paste the python script, and hit Run. 

## 🛠 Next Steps
To run this game project:
1. Open **Godot 4.x**.
2. Click **Import** and locate the `project.godot` file in this directory.
3. Once opened, attach the `Player.gd` script to a CharacterBody2D node decorated with your 2D Sprite to see the movement mechanics in action!

## 📦 GitHub Deployment
The project has been prepared locally and committed to Git. To push it to your GitHub account:
1. Create an empty repository on GitHub.
2. Link it using: `git remote add origin <your-repo-url>`
3. Push using: `git push -u origin main`
