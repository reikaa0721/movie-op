"""Foley composition, in seconds. Apply once to the instrumental master."""

from .music import *


def finish():
    y, _ = sf.read("out/mix.wav", dtype="float32")
    fx = np.zeros_like(y)
    rng = np.random.default_rng(313)

    def at(a, d, amp, kind, p=0):
        n = int(d * S)
        t = np.arange(n) / S
        u = t / d
        env = np.sin(np.pi * u) ** 2
        noise = rng.normal(size=n)
        if kind == "air":
            x = filt(noise, [500, 4050], "bandpass") * env
        if kind == "rail":
            x = (
                (
                    filt(noise, 470)
                    + np.sin(t * 2 * np.pi * (80 + np.sin(t * 2) * 2)) * 0.026
                )
                * env
                * (0.82 + 0.18 * np.sin(16 * t))
            )
        if kind == "step":
            x = (
                np.sin(2 * np.pi * (76 * t + 1 - np.exp(-43 * t))) + filt(noise, 1900)
            ) * np.exp(-t * 24)
        if kind == "bell":
            x = (
                sum(
                    np.sin(2 * np.pi * f * t) * np.exp(-k * t)
                    for f, k in [(1174.66, 3), (1760, 5), (2940, 8)]
                )
                / 3
            )
        if kind == "hit":
            x = np.sin(2 * np.pi * (43.65 * t + 3 - 3 * np.exp(-10 * t))) * np.exp(
                -3.8 * t
            ) + filt(noise, 2200) * np.exp(-12 * t)
        if kind == "snap":
            x = filt(noise, 840, "high") * np.exp(-46 * t) + np.sin(
                2 * np.pi * (t * 630 + 8 * np.sqrt(t))
            ) * np.exp(-26 * t)
        start = int(a * S)
        fx[start : start + n] += amp * x[:, None] * np.sqrt([1 - p, 1 + p])

    for a in [0, 1.6, 35.49, 36.31, 37.12, 37.9]:
        at(a, 0.28, 0.17, "step")
        at(a + 0.15, 0.24, 0.078, "step")
    for a in [0, 35.1, 64, 82.85]:
        at(a, 1.5, 0.076, "air", -0.35)
    for a in [8.85, 15, 83.27]:
        at(a, 6, 0.39, "rail", 0.35)
    for a in [3.2, 6.4, 28.8, 38.4, 44.8, 51.2, 57.6, 70.4, 76.8]:
        at(a, 1.64, 0.21, "hit")
    for a in [
        5.95,
        14,
        18.84,
        26.05,
        37.66,
        46.86,
        50.53,
        57.17,
        63.51,
        69.78,
        76.29,
        82.5,
    ]:
        at(a, 0.95, 0.093, "air", 0.5)
    for j in range(16):
        at(38.4 + 0.4 * j, 0.25, 0.16, "step", 0.45 * (-1) ** j)
    for a in [26.42, 31.2, 78.4, 82.36]:
        at(a, 0.34, 0.13, "snap")
    for a in [8.86, 9.26, 63.96, 83.26, 88.87]:
        at(a, 1.1, 0.075, "bell", -0.56)
    sf.write("out/foley.flac", fx, S, subtype="PCM_24")
    y *= np.interp(
        np.arange(N) / S,
        [0, 1, 34.9, 35.5, 37.4, 38.4, 82.1, 82.48, 83.2, 83.5, 89.6, 90],
        [0.73, 1, 1, 0.24, 0.27, 1, 1, 0.04, 0.1, 0.96, 0.92, 0],
    )[:, None]
    total = 0.886 * y + 0.68 * fx
    a = np.abs(total)
    total = np.sign(total) * np.where(
        a > 0.55, 0.55 + 0.18 * np.tanh((a - 0.55) / 0.18), a
    )
    sf.write("out/master.wav", total, S, subtype="PCM_24")


if __name__ == "__main__":
    finish()
