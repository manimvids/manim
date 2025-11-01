"""
Concatenate videos using ffmpeg directly (more memory efficient)
"""

import subprocess
import os

# Paths
base_dir = r"C:\Users\victo\OneDrive\Desktop\uptop videos\manimations"
video_dir = os.path.join(base_dir, "media", "videos", "module1_intro", "1080p60")
output_dir = os.path.join(base_dir, "video_files")
output_file = os.path.join(output_dir, "Module_1_Introduction_to_Quality_and_Six_Sigma.mp4")
file_list_path = os.path.join(base_dir, "concat_list.txt")

# Ensure output directory exists
os.makedirs(output_dir, exist_ok=True)

# Scene order
scenes = [
    "IntroScene.mp4",
    "WhatIsQuality.mp4",
    "ProcessImprovement.mp4",
    "SixSigmaPrinciples.mp4",
    "KeyBenefits.mp4",
    "DMAICFramework.mp4",
    "ClosingScene.mp4"
]

print("=" * 80)
print("CONCATENATING MODULE 1 VIDEOS USING FFMPEG")
print("=" * 80)
print()

# Create file list for ffmpeg
with open(file_list_path, "w") as f:
    for scene in scenes:
        video_path = os.path.join(video_dir, scene)
        if os.path.exists(video_path):
            # Use absolute path with forward slashes for ffmpeg
            abs_path = os.path.abspath(video_path).replace("\\", "/")
            f.write(f"file '{abs_path}'\n")
            size_mb = os.path.getsize(video_path) / (1024 * 1024)
            print(f"✓ {scene} ({size_mb:.2f} MB)")
        else:
            print(f"✗ ERROR: {scene} not found!")
            exit(1)

print()
print("=" * 80)
print("Running ffmpeg concatenation...")
print("=" * 80)
print()

# Run ffmpeg
ffmpeg_cmd = [
    "ffmpeg",
    "-f", "concat",
    "-safe", "0",
    "-i", file_list_path,
    "-c", "copy",
    "-y",  # Overwrite output file
    output_file
]

try:
    result = subprocess.run(
        ffmpeg_cmd,
        check=True,
        capture_output=True,
        text=True
    )
    
    print("✅ SUCCESS!")
    print()
    print("=" * 80)
    print("MODULE 1 VIDEO COMPLETE!")
    print("=" * 80)
    print()
    
    final_size_mb = os.path.getsize(output_file) / (1024 * 1024)
    print(f"📹 Video saved to:")
    print(f"   {output_file}")
    print()
    print(f"📊 File size: {final_size_mb:.2f} MB")
    print(f"📋 Scenes: {len(scenes)}")
    print()
    print("Scene order:")
    for i, scene in enumerate(scenes, 1):
        print(f"  {i}. {scene.replace('.mp4', '')}")
    print()
    print("=" * 80)
    
    # Clean up
    os.remove(file_list_path)
    
except subprocess.CalledProcessError as e:
    print(f"❌ ERROR: {e}")
    print(f"\nStderr: {e.stderr}")
    exit(1)
except Exception as e:
    print(f"❌ ERROR: {e}")
    exit(1)
