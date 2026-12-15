"""Run QC on the muxed master and extract contact sheets at shot boundaries."""

from .film import timeline
import hashlib, subprocess, json
from pathlib import Path
from PIL import Image
import numpy as np


def inspect(movie):
    proc = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", movie]
    )
    video, audio = json.loads(proc)["streams"]
    assert (
        video["width"],
        video["height"],
        video["r_frame_rate"],
        video["nb_frames"],
    ) == (1920, 1080, "30/1", "2700")
    for x in (video, audio):
        assert abs(float(x["duration"]) - 90) < 0.0334
    report = {
        "sha256": hashlib.sha256(Path(movie).read_bytes()).hexdigest(),
        "streams": [
            {k: t[k] for k in ["codec_name", "duration", "nb_frames", "start_time"]}
            for t in [video, audio]
        ],
    }
    w, h = 160, 90
    args = [
        "ffmpeg",
        "-xerror",
        "-loglevel",
        "error",
        "-threads",
        "2",
        "-i",
        movie,
        "-vf",
        "scale=160:90:flags=area",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]
    picks = {}
    boards = [Image.new("RGB", (w * 8, h * 10)) for _ in range(3)]
    for j, ((a, n), (b, _)) in enumerate(zip(timeline, timeline[1:])):
        for k, t in enumerate((a, (a + b) // 2, b - 1)):
            picks[t] = (k, j)
    delta = []
    means = []
    prev = None
    with subprocess.Popen(args, stdout=subprocess.PIPE) as p:
        for i in range(2700):
            frame = p.stdout.read(w * h * 3)
            pic = np.frombuffer(frame, np.uint8).reshape(h, w, 3)
            if i in picks:
                k, j = picks[i]
                boards[k].paste(Image.fromarray(pic), (j % 8 * w, j // 8 * h))
            means.append(float(pic.mean()))
            if prev is not None:
                delta.append(float(np.abs(pic.astype("i2") - prev).mean()))
            prev = pic
        assert p.stdout.read() == b""
    if p.returncode:
        raise ValueError(p.returncode)
    for k, img in enumerate(boards):
        img.save("docs/" + ["in", "middle", "out"][k] + ".jpg", quality=94)
    report.update(
        near_black=[i for i, v in enumerate(means) if v < 6],
        near_white=[i for i, v in enumerate(means) if v > 245],
        large_changes=[i + 1 for i, v in enumerate(delta) if v > 125],
    )
    Path("docs/qc.json").write_text(json.dumps(report, indent=2))
    print(report)


if __name__ == "__main__":
    inspect("out/final.mp4")
