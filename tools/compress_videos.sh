#!/usr/bin/env bash
# Re-encode the robot recordings for the web (H.264, 720p, fast start) and grab a poster frame.
set -euo pipefail
cd "$(dirname "$0")/.."
FFMPEG=$(.venv/bin/python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())")
OUT=docs/assets/videos
encode() {
  local source="$1" name="$2" poster_at="$3"
  "$FFMPEG" -loglevel error -y -i "$source" -vf "scale=-2:720,fps=30" -c:v libx264 -preset slow -crf 28 \
    -pix_fmt yuv420p -movflags +faststart -an "$OUT/$name.mp4"
  "$FFMPEG" -loglevel error -y -ss "$poster_at" -i "$OUT/$name.mp4" -frames:v 1 -q:v 4 "$OUT/$name.jpg"
}
encode "$HOME/Videos/tracy_causal_diagnosis_cramera.mp4" tracy_causal_diagnosis 00:00:52
encode "$HOME/Videos/hsr_grasp_not_held.mp4" hsr_grasp_not_held 00:00:20
encode "$HOME/Videos/hsr_milk_carton_not_held.mp4" hsr_milk_carton_not_held 00:00:20
encode_with_audio() {
  local source="$1" name="$2" poster_at="$3"
  "$FFMPEG" -loglevel error -y -i "$source" -vf "scale=-2:720,fps=30" -c:v libx264 -preset slow -crf 28 \
    -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 128k "$OUT/$name.mp4"
  "$FFMPEG" -loglevel error -y -ss "$poster_at" -i "$OUT/$name.mp4" -frames:v 1 -q:v 4 "$OUT/$name.jpg"
}
encode "$HOME/Downloads/panda_expo_demo/inference3b_stacking_with_causal_correction.mp4" panda_first_iteration 00:00:40
encode "$HOME/Videos/varied_failures (1).mp4" panda_updated_iteration 00:00:30
encode "$HOME/Videos/hsr_pour_water_isaac_1080p.mp4" pour_water 00:00:14
encode "$HOME/Videos/hsr_pour_wet_cup_slips_1080p.mp4" pour_wet_cup_slips 00:00:20
encode "$HOME/Videos/hsr_pour_weissbier_final_1080p.mp4" pour_beer_stop_at_rim 00:00:24
encode "$HOME/Videos/hsr_pour_weissbier_physics_foam_1080p.mp4" pour_beer_physics_foam 00:00:26
encode_with_audio "$HOME/Videos/hsr_pour_weissbier_ein_prosit_singing_1080p.mp4" pour_beer_ein_prosit 00:00:22
ls -la "$OUT"
