# Find Chromium's rare "tiled" render glitch in a finished MP4: a single frame where the whole
# picture is repeated as a grid of small copies. Measured on Ep 1 (1920x1080), the copies repeat
# every 780 px across and 380 px down, so a glitch frame almost exactly matches itself shifted by
# that amount (score < 0.1), while real frames never do (score > 0.4, flashes and fades included).
# usage: whisperx-env/bin/python dangerously-yours-tools/find-glitch-frames.py <video.mp4> [fps]
# Fix: render the flagged frames again with check-frames.mjs (scale 1) and overlay them
# into the video with ffmpeg overlay=enable='eq(n,FRAME)'.
import subprocess, sys
import numpy as np

video = sys.argv[1]
fps = float(sys.argv[2]) if len(sys.argv) > 2 else 30
W, H = 480, 270
DX, DY = 195, 95  # 780 px and 380 px at this 1/4 scale
proc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", video,
                         "-vf", f"scale={W}:{H}", "-pix_fmt", "gray", "-f", "rawvideo", "-"],
                        stdout=subprocess.PIPE)
found, n = [], 0
while True:
    buf = proc.stdout.read(W * H)
    if len(buf) < W * H:
        break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.float32)
    base = np.abs(fr[:, 60:] - fr[:, :-60]).mean() + np.abs(fr[40:] - fr[:-40]).mean() + 1e-3
    tile = np.abs(fr[:, DX:] - fr[:, :-DX]).mean() + np.abs(fr[DY:] - fr[:-DY]).mean()
    score = tile / base
    if score < 0.25:
        found.append((n, score))
    n += 1
for i, s in found:
    t = i / fps
    print(f"frame {i}  ({int(t // 60)}:{t % 60:05.2f})  score {s:.3f}")
print(f"{len(found)} glitch frame(s) in {n}")
