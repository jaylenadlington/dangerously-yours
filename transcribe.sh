#!/usr/bin/env bash
# Usage: ./transcribe.sh path/to/voiceover.(wav|mp3|m4a) [model]
# Writes <name>.json (with per-word start/end times) next to the audio file.
set -euo pipefail
AUDIO="$1"; MODEL="${2:-small}"
export PYANNOTE_METRICS_ENABLED=0
DIR="$(cd "$(dirname "$0")" && pwd)"
"$DIR/whisperx-env/bin/whisperx" "$AUDIO" --model "$MODEL" --language en \
  --device cpu --compute_type int8 --output_format json \
  --output_dir "$(dirname "$AUDIO")"
