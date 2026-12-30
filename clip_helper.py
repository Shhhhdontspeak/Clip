#!/usr/bin/env python3
"""Cut a vertical 1080x1920 clip from a longer video. Needs FFmpeg installed.

Usage:
    python clip_helper.py input.mp4 1:30 2:05 short.mp4
"""
import argparse
import shutil
import subprocess
import sys


def seconds(text):
    """Turn '90', '1:30' or '0:01:30' into seconds."""
    total = 0.0
    for part in text.split(":"):
        total = total * 60 + float(part)
    return total


def main():
    parser = argparse.ArgumentParser(description="Make a vertical Short.")
    parser.add_argument("source")
    parser.add_argument("start", type=seconds)
    parser.add_argument("end", type=seconds)
    parser.add_argument("output")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("FFmpeg not found. Install it and add it to PATH.")
    if args.end <= args.start:
        sys.exit("End time must be after start time.")

    # Fit the whole frame inside 9:16 and pad the rest with black bars.
    video_filter = (
        "scale=1080:1920:force_original_aspect_ratio=decrease,"
        "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1"
    )
    subprocess.run(
        [
            "ffmpeg", "-n",
            "-ss", str(args.start),
            "-i", args.source,
            "-t", str(args.end - args.start),
            "-vf", video_filter,
            "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            args.output,
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
