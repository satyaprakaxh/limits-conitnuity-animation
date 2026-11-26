#!/usr/bin/env bash
# Renders all six scenes at 1080p30 and joins them into one MP4 (no audio).
set -euo pipefail
cd "$(dirname "$0")"
SCENES="Scene1_Hook Scene2_Concept Scene3_Intuition Scene4_WorkedExample Scene5_Interpretation Scene6_Summary"
manim -r 1920,1080 --frame_rate 30 animation.py $SCENES
OUT=media/videos/animation/1080p30
: > list.txt
for s in $SCENES; do echo "file '$OUT/$s.mp4'" >> list.txt; done
ffmpeg -y -f concat -safe 0 -i list.txt -c:v libx264 -pix_fmt yuv420p -crf 18 -an \
  ../LimitsContinuity_E25B070545_Video.mp4
rm list.txt
