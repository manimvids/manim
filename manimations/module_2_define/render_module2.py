"""
Script to render all Module 2 scenes
"""

import subprocess
import os

# Get the directory of this script
script_dir = os.path.dirname(os.path.abspath(__file__))
module_file = os.path.join(script_dir, "module2_define_phase.py")

# List of all scenes in order
scenes = [
    "Scene1_ImprovementOpportunities",
    "Scene2_ProjectScope",
    "Scene3_ProjectCharter",
    "Scene4_VoiceOfCustomer",
    "Scene5_SIPOC",
    "Scene6_Module2Closing"
]

def render_scene(scene_name):
    """Render a single scene"""
    print(f"\n{'='*60}")
    print(f"Rendering: {scene_name}")
    print(f"{'='*60}\n")
    
    cmd = [
        "manim",
        "-pqh",  # Preview, quality high, 1080p60
        module_file,
        scene_name
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print(f"\n✓ Successfully rendered {scene_name}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Error rendering {scene_name}: {e}")
        return False

def render_all():
    """Render all scenes"""
    print("Starting Module 2 - Define Phase rendering...")
    print(f"Total scenes: {len(scenes)}\n")
    
    results = {}
    for i, scene in enumerate(scenes, 1):
        print(f"\nScene {i}/{len(scenes)}")
        results[scene] = render_scene(scene)
    
    # Summary
    print(f"\n{'='*60}")
    print("RENDERING SUMMARY")
    print(f"{'='*60}")
    
    successful = sum(1 for success in results.values() if success)
    print(f"\nSuccessful: {successful}/{len(scenes)}")
    
    if successful < len(scenes):
        print("\nFailed scenes:")
        for scene, success in results.items():
            if not success:
                print(f"  ✗ {scene}")
    else:
        print("\n✓ All scenes rendered successfully!")
    
    print(f"\n{'='*60}\n")

if __name__ == "__main__":
    render_all()
