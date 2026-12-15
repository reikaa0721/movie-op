import sys, subprocess, argparse, os
from pathlib import Path
from .film import *
from . import music


def run(*args):
    subprocess.run(list(map(str, args)), check=True)


def render(w, name):
    h = w * 9 // 16
    n = opts.shot
    start, stop = (timeline[n - 1][0], timeline[n][0]) if n else (0, 2700)
    files = []
    for a in range(start, stop, 300):
        b = min(stop, a + 300)
        target = f"out/{name}-{a}-{b}.mp4"
        files.append(target.split("/")[1])
        if opts.resume and Path(target).exists():
            continue
        print(name, a, b, flush=True)
        cmd = f"ffmpeg -nostdin -loglevel error -y -f rawvideo -pix_fmt bgra -s {w}x{h} -r 30 -i - -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 2 -preset veryfast -crf {16 if w>1000 else 18} -g 60 -an out/{name}-temp.mp4"
        with subprocess.Popen(cmd.split(), stdin=subprocess.PIPE) as p:
            for f in range(a, b):
                p.stdin.write(frame(f, w).tobytes())
        if p.returncode:
            raise RuntimeError()
        os.replace(f"out/{name}-temp.mp4", target)
    Path("out/files").write_text("".join("file " + i + "\n" for i in files))
    run(
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "concat",
        "-i",
        "out/files",
        "-ss",
        start / 30,
        "-t",
        (stop - start) / 30,
        "-i",
        "out/master.wav",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "256k",
        "-movflags",
        "+faststart",
        "out/" + name + ".mp4",
    )


p = argparse.ArgumentParser()
p.add_argument("task")
p.add_argument("--preset", default="preview")
p.add_argument("--resume", action="store_true")
p.add_argument("--shot", type=int)
opts = p.parse_args()
Path("out").mkdir(exist_ok=True)
if opts.task == "render":
    render(
        dict(preview=640, review=960, final=1920)[opts.preset],
        opts.preset if not opts.shot else "shot" + str(opts.shot),
    )
elif opts.task == "music":
    from .foley import finish

    music.build()
    finish()
elif opts.task == "setup":
    music.setup()
elif opts.task == "verify":
    run("ffmpeg", "-v", "error", "-xerror", "-i", "out/final.mp4", "-f", "null", "-")
