"""Encode consecutive 24 fps PNG files and sample every second for review."""
import argparse
from pathlib import Path
import subprocess
import math
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("frames", type=Path, help="Directory containing only sequential ####.png frames")
p.add_argument("count", type=int)
args = p.parse_args()
folder = args.frames.resolve()
files = sorted(folder.glob("*.png"))
if not files or len(files) != args.count or args.count < 1:
    p.error("Expected exactly %d PNG frames" % args.count)
first = int(files[0].stem)
if any(f.name != f"{i:04d}.png" for i,f in enumerate(files,first)):
    p.error("Require consecutive 4-digit PNG filenames")
base = ["ffmpeg","-nostdin","-v","error","-n","-framerate","24","-start_number",str(first),"-i",str(folder/"%04d.png")]
subprocess.run(base+["-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart",str(folder.parent/"preview.mp4")],check=True)
cols = min(5, math.ceil(args.count/24))
rows = math.ceil(args.count/(24*cols))
vf = f"select='not(mod(n,24))',scale=180:-2,tile={cols}x{rows}:padding=3:margin=3"
subprocess.run(base+["-vf",vf,"-frames:v","1",str(folder.parent/"seconds.png")],check=True)
