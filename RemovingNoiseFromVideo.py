import os
import subprocess
from datetime import datetime

import os

video_folder = os.path.expanduser(
    r"~/Documents/League of Legends/Highlights"
)

video_extensions = (".mp4", ".mkv", ".avi", ".mov")

output_folder = os.path.join(video_folder, "output")

# Ensure output folder exists
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
    print("Created output folder")
else:
    print(f"Output folder already exists: {output_folder}")

# Find video files
video_files = [f for f in os.listdir(video_folder) if f.lower().endswith(video_extensions)]

if not video_files:
    raise FileNotFoundError("No video files found!")

input_filename = video_files[0]
input_video = os.path.join(video_folder, input_filename)

# Extract original name without extension
base_name = os.path.splitext(input_filename)[0]

# Timestamp
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# New filename
output_filename = f"{base_name}_denoised_{timestamp}.mkv"
output_video = os.path.join(output_folder, output_filename)

print("Starting denoise process 🚀")

ffmpeg_command = [
    "ffmpeg",
    "-hwaccel", "cuda",
    "-i", input_video,

    "-vf", "hqdn3d=2:2:4:4",

    "-c:v", "h264_nvenc",
    "-preset", "p7",
    "-rc", "vbr",
    "-cq", "18",
    "-b:v", "0",
    "-maxrate", "12M",
    "-bufsize", "24M",

    "-spatial-aq", "1",
    "-temporal-aq", "1",
    "-aq-strength", "8",

    "-c:a", "copy",
    "-map", "0",

    output_video
]

subprocess.run(ffmpeg_command)

print("Done ✅")
print("Saved to:", output_video)
