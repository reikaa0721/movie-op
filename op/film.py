import skia as s, numpy as np, re, random
from math import *
from functools import lru_cache

K = "0a1224"
B = "1b304b"
W = "fff6dc"
R = "ef382f"
Y = "ffd961"
A = "73ebe5"
F = "ffd9bf"
H = "ce807c"
D = "902239"


def col(h):
    return int(("ff" if len(h) == 6 else "") + h, 16)


@lru_cache(2048)
def ink(h, w=0):
    p = s.Paint(Color=col(h), AntiAlias=True)
    if w:
        p.setStyle(s.Paint.kStroke_Style)
        p.setStrokeWidth(w)
    return p


def rect(x, y, w, h, f):
    c.drawRect(s.Rect.MakeXYWH(x, y, w, h), ink(f))


def grad(x, y, w, h, a, b):
    p = s.Paint()
    p.setShader(s.GradientShader.MakeLinear([(x, y), (x, y + h)], [col(a), col(b)]))
    c.drawRect(s.Rect.MakeXYWH(x, y, w, h), p)


def oval(x, y, r, h, f, w=0):
    c.drawOval(s.Rect.MakeLTRB(x - r, y - h, x + r, y + h), ink(f, w))


def o(x, y, r, f, w=0):
    oval(x, y, r, r, f, w)


def line(x, y, u, v, f, w=2):
    c.drawLine(x, y, u, v, ink(f, w))


def tr(x=0, y=0, z=1, a=0, sy=None):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(z, z if sy is None else sy)


def end():
    c.restore()


@lru_cache(640)
def path(d):
    it = iter(re.findall(r"[MLCQZ]|-?\d+(?:\.\d+)?", d))
    p = s.Path()
    for k in it:
        if k == "Z":
            p.close()
            continue
        fn, n = {
            "M": (p.moveTo, 2),
            "L": (p.lineTo, 2),
            "Q": (p.quadTo, 4),
            "C": (p.cubicTo, 6),
        }[k]
        fn(*(float(next(it)) for _ in range(n)))
    return p


def P(d, f, w=0):
    p = path(d)
    c.drawPath(p, ink(f, w))


def poly(f, *v):
    p = s.Path()
    p.moveTo(*v[:2])
    for i in range(2, len(v), 2):
        p.lineTo(*v[i : i + 2])
    p.close()
    c.drawPath(p, ink(f))


fonts = [
    s.Typeface.MakeFromFile(
        "/usr/share/fonts/opentype/noto/Noto" + n + "CJK-Bold.ttc", 2
    )
    for n in ["Sans", "Serif"]
]


def txt(x, y, st, h=24, f=W, center=False, ser=0):
    ft = s.Font(fonts[ser], h)
    ft.setSubpixel(True)
    c.drawString(st, x - ft.measureText(st) * 0.5 * center, y, ft, ink(f))


def smooth(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def eye(t, op=1, boy=False):
    tr(0, 0, 1, 0, 0.06 + 0.94 * op)
    P("M-51 -4 Q-18 -39 38 -14 Q41 0 50 10 Q-15 25 -51 -4", "fff9ea")
    c.save()
    c.clipPath(path("M-51 -4 Q-18 -39 38 -14 Q41 0 50 10 Q-15 25 -51 -4"), True)
    x = 10 + 5 * sin(t * 2)
    o(x, -6, 23, K)
    o(x, -4, 19, B if not boy else D)
    o(x, 1, 16, A if not boy else Y)
    o(x, -6, 13, K)
    for j in range(12):
        a = j * 0.21 + 0.3
        line(
            x + 13 * cos(a),
            -5 + 13 * sin(a),
            x + 18 * cos(a),
            -5 + 18 * sin(a),
            K,
            0.55,
        )
    rect(-55, -26, 110, 22, "70091729")
    o(x, -2, 7, R)
    o(x, -2, 4.2, W)
    line(x, -13, x, 8, K, 1)
    o(x - 11, -11, 5, "ffffff")
    o(x + 12, 5, 2, W)
    end()
    P("M-63 -16 L-49 -11 Q-6 -42 40 -14 Q-13 -29 -50 -1 L-69 -23 L-45 -14", K)
    P("M-51 -4 Q-35 11 -13 14 M18 16 L33 14", K, 1.4)
    end()
    P("M-48 -29 Q-15 -47 28 -27", D, 1.3)
    P("M-57 -50 Q-21 -64 40 -41 Q-35 -54 -57 -45", K)


def head(t, boy=False, op=1, speak=0, wind=1):
    # profile, facing east
    hair = "eef9ee" if boy else K
    shade = "88a3b9" if boy else B
    tr(0, 0, 1.0)
    for j in range(6):
        tr(-72, 8 + j * 10, 1, sin(t * 5 + j) * 7 * wind + 18 * j - 54)
        P("M35 -43 Q-41 -66 -125 36 Q-80 9 -12 21 L35 36", shade if j == 0 else hair)
        end()
    P(
        "M-102 -68 Q-39 -161 72 -96 Q123 -70 109 -8 L129 28 L111 34 L107 52 L99 60 Q95 91 79 94 L9 80 L-33 145 L-105 103 L-65 9Z",
        H,
    )
    P(
        "M-40 -29 L58 -114 Q115 -90 108 -7 L128 27 L109 33 L106 51 L98 60 Q94 89 80 91 L21 75 L-30 30Z",
        F,
    )
    poly("fbad95", 109, -3, 111, 24, 128, 27)
    line(117, 29, 103, 31, D, 1.5)
    line(106, 51, 81, 49 + speak * 5, K, 1.8)
    if speak:
        poly(D, 105, 51, 80, 49, 100, 52 + 8 * speak)
    line(93, 62, 99, 62, W, 2)
    tr(72, -12, 0.57, -6)
    eye(t, op, boy)
    end()
    for j in range(5):
        line(49 + j * 4, 11, 46 + j * 4, 16, H, 0.8)
    P(
        "M-35 81 Q-13 36 12 -47 L21 -17 L43 -92 Q73 -27 86 -31 L70 -83 Q102 -38 126 -32 Q100 -52 103 -84 L127 -55 Q99 -169 -38 -160 Q-178 -141 -144 18 L-178 84 L-83 58 L-112 108Z",
        hair,
    )
    P(
        "M-141 -23 Q-103 -160 44 -139 Q-109 -172 -145 -59 L-164 -15 L-128 -41 M-87 -78 Q-30 -145 58 -120 Q20 -115 -18 -95 L-14 -104 M-111 45 L-59 -46 L-75 24 L-47 -13 L-78 50",
        shade,
    )
    P("M-123 -89 Q-47 -190 72 -127 M76 -124 Q112 -102 120 -77", W, 2.5)
    P(
        "M-135 -49 Q-108 -131 21 -154 M-96 -23 Q-59 -127 58 -130 M9 -98 L-8 -21 L-33 40 M40 -120 Q39 -44 60 -35",
        shade,
        1.8,
    )
    for j in range(3):
        tr(22 - j * 14, -92, 0.83 + j * 0.14, wind * 8 * sin(5 * t + j) - 6 * j)
        P("M-17 -5 Q-1 52 -19 118 Q10 67 0 -9", hair)
        end()
    if not boy:
        line(-78, -60, -14, -90, R, 6)
        line(-72, -47, -32, -65, W, 3)
        o(-42, 8, 38, "ae496476")
        o(-42, 8, 33, A, 1.8)
        o(-42, 8, 26, K)
        o(-42, 8, 17, R, 3)
        o(-42, 8, 7, W)
        P("M-43 40 Q-55 100 -3 145", A, 2)
    else:
        line(-26, 11, -30, 65, K, 2)
        poly(R, -30, 45, -21, 62, -32, 79, -38, 62)
    end()


def bust(t, boy=False, op=1, speak=0, angle=0):
    f = B if boy else R
    g = K if boy else D
    P("M-124 114 L-51 90 L25 116 L91 178 L140 410 L-227 410 L-178 195Z", f)
    tr(0, 2 * sin(t * 3), 1, angle)
    head(t, boy, op, speak)
    end()
    P("M-204 184 L-158 61 L-66 75 L20 159 L54 127 L84 183 L49 228 L-57 155Z", g)
    poly(f, -206, 178, -162, 57, -78, 75, 27, 165, -37, 150, -145, 175)
    P("M-165 58 L-80 73 L21 161 L-48 127 L-167 91Z", W if boy else "ff8260")
    line(37, 183, 72, 377, W, 5)
    line(-135, 100, -61, 128, K, 4)
    P(
        "M-201 407 L-169 212 Q-101 118 -27 217 L-68 191 L-108 215 L-116 257 L-81 236 L-106 271 L-142 405",
        g,
    )
    txt(-83, 287, "Ø / 09" if not boy else "Ø / 00", 19, W)


def sky(t, inv=False):
    grad(-500, -850, 2400, 1520, K if not inv else D, "539bb8" if not inv else R)
    grad(-500, 230, 2400, 520, "3d7ea5" if not inv else "e53936", "ffe2bd")
    rng = random.Random(35)
    for j in range(62):
        x = (rng.randrange(2100) - t * (2 + j % 7)) % 2100 - 510
        y = rng.randrange(-230, 608)
        poly(
            "2cfdf3db",
            x,
            y,
            x + 100,
            y - 4,
            x + 158,
            y - 12,
            x + 290,
            y - 4,
            x + 480,
            y,
        )


def sun(x, y, r, t, red=False):
    o(x, y, r * 1.25, "24fff5b8")
    o(x, y, r * 1.14, W, 1)
    o(x, y, r, R if red else W)
    o(x, y, r * 0.74, K if red else Y, 2)
    tr(x, y, 1, t * 3)
    for i in range(48):
        line(0, -r * 1.15, 0, -r * (1.22 if i % 4 == 0 else 1.175), W, 2)
        c.rotate(7.5)
    end()
    line(x, y - r * 1.4, x, y + 1.4 * r, K, 3)
    rect(x - 4, y - 6, 8, 12, K)


def town(t, offset=0, lev=0):
    for k, f in enumerate(["668ba0", "365674", B, K]):
        rng = random.Random(12 + k)
        sp = 56 + k * 27
        for j in range(ceil(2600 / sp)):
            x = j * sp - 370 - offset * (0.16 + 0.28 * k) % (sp * 4)
            y = 340 + k * 94 - ((j % 4 * 99 + k * 87) % 150 + 50) + lev
            w = sp - 5
            rect(x, y, w, 1050, f)
            poly(
                "4406152b",
                x + w * 0.67,
                y,
                x + w,
                y,
                x + w,
                y + 900,
                x + w * 0.67,
                y + 900,
            )
            rect(x, y, w * 0.15, 815, "40fff4b3")
            rect(x + 12, y - 21, w * 0.35, 21, f)
            line(x + w * 0.4, y, x + w * 0.4, y - 70, f, 2)
            o(x + w * 0.4, y - 70, 2, R)
            for m in range(8):
                rect(
                    x + 6,
                    y + 13 + m * 19,
                    w * 0.55,
                    3,
                    "504bd5de" if m % 4 else "8affdb89",
                )
            if j % 4 == 0:
                txt(x + 8, y + 214, "0" + str(k), 29, "78a5c4cb")


def wires(t, y):
    for j in range(4):
        tr(0, y + j * 13)
        P("M-500 -180 Q420 230 1850 -143", K, 2 + j)
        end()
    for i in range(3):
        x = i * 800 - 420 - t % 800
        rect(x, y - 150, 23, 1100, K)
        rect(x - 30, y - 73, 135, 10, K)
        line(x, y + 130, x + 93, y - 70, K, 9)


def hand(f=F, flex=0, short=False):
    if not short:
        # forearm and cuff
        poly(f, -470, -41, -11, -21, 22, -22, 29, 17, -470, 40)
        poly(H, -14, 15, 16, 12, -198, 35, -240, 28)
        if flex < 5:
            poly(R if f == F else B, -522, -71, -46, -49, -34, 48, -485, 70)
            poly(K, -74, -48, -44, -49, -33, 46, -65, 47)
            line(-90, -49, -80, 51, W, 7)
    P("M-17 -22 L27 -31 L75 -27 L85 9 L44 28 L-12 20Z", f)
    for j, l in enumerate([68, 81, 72, 54]):
        tr(64, -20 + 12 * j, 1, (j - 1) * 9 + flex * (j + 1))
        poly(f, -20, -10, l * 0.5, -6, l, 0, l + 1, 4, l - 7, 6, l * 0.55, 4, 0, 9)
        line(l * 0.56, 4, l, 6, H, 1)
        line(l * 0.52, -3, l * 0.57, 1, H, 1)
        end()
    tr(15, -8, 1, -48 + flex * 2)
    P("M-10 -13 Q15 -23 41 -14 L71 -12 Q79 -3 50 0 L26 1 L12 19Z", f)
    end()
    poly(H, -7, 12, 33, 17, 65, 10, 32, 28, -7, 20)


def person(t, boy=False, mode="run", phase=0):
    run = mode == "run"
    sit = mode == "sit"
    fly = mode == "fly"
    q = phase if run else t * 2
    coat = B if boy else R
    shadow = K if boy else D
    tr(0, 21 * abs(sin(q)) - 18 if run else 0)

    def leg(side):
        a = (
            sin(q) * 48 + 9
            if run
            else (
                (82 if sit else -32 + 21 * sin(q))
                if side
                else (71 if sit else 42 + 12 * cos(q))
            )
        )
        if run and side:
            a = 18 - a
        if mode == "stand":
            a = -9 if side else 6
        bend = (
            -(56 + 47 * cos(q) * (1 if side else -1))
            if run
            else -a - 6 if sit else -7 if mode == "stand" else (-39 if side else -62)
        )
        if run:
            k = (q / (2 * pi) + (0.5 if side else 0)) % 1
            # heel strike, planted sole, push off, airborne recovery
            nodes = [
                (0, 146, 336),
                (0.21, 0, 370),
                (0.41, -144, 333),
                (0.57, -212, 207),
                (0.74, -62, 172),
                (0.91, 155, 265),
                (1, 146, 336),
            ]
            for (k0, x0, y0), (k1, x1, y1) in zip(nodes, nodes[1:]):
                if k <= k1:
                    v = (k - k0) / (k1 - k0)
                    xx = x0 + (x1 - x0) * v
                    yy = y0 + (y1 - y0) * v
                    break
            beta = acos(min(1, hypot(xx, yy) / 370)) * 180 / pi
            a = atan2(xx, yy) * 180 / pi + beta
            bend = -2 * beta
        tr(-11 if side else 10, 0, 1, -a)
        poly(K, -47, -31, 45, -25, 32, 204, -26, 206, -49, 62)
        poly(B, -36, 12, -20, 40, -13, 169, -29, 101)
        tr(0, 186, 1, -bend)
        o(0, 0, 32, K)
        poly(K, -31, -6, 33, -5, 15, 184, -16, 184, -34, 67)
        rect(-21, 145, 40, 49, W)
        rect(-21, 152, 40, 9, R)
        tr(0, 184, 1, a + bend + max(0, 50 * sin((k - 0.4) * pi * 2)) if run else 0)
        poly(K, -30, -14, 19, -12, 69, 22, 76, 40, -32, 38)
        poly(W, -32, 26, 72, 27, 77, 40, -32, 39)
        line(8, 0, 38, 18, R, 9)
        end()
        end()
        end()

    leg(True)
    leg(False)
    tr(0, 0, 1, 24 if run else -10 if sit else 2 + 3 * sin(q))

    def arm(side):
        a = (
            (-1 if side else 1) * cos(q - 1.24) * 66 - 22
            if run
            else (
                25
                if sit
                else (114 + 12 * sin(q) if not side else -58) if fly else -8 + side * 13
            )
        )
        b = 88 + sin(q) * 13 if run else 31 if sit else 17 if fly else 8
        f = shadow if side else coat
        tr(-18, -207, 1, -a)
        o(0, 0, 41, f)
        poly(f, -41, 0, 40, -6, 35, 133, -35, 143, -48, 60)
        poly(shadow, -39, 2, -15, 42, -24, 88, -9, 74, -34, 135)
        rect(-37, 68, 71, 12, W if not side else B)
        tr(0, 129, 1, -b)
        o(0, 0, 36, f)
        poly(f, -37, 0, 35, -8, 31, 117, -27, 125)
        rect(-31, 104, 63, 25, K)
        tr(0, 132, 0.56, 90)
        hand(H if side else F, 1 if fly else 11, True)
        end()
        end()
        end()

    arm(True)
    poly(coat, -79, -230, 16, -259, 68, -173, 60, -101, 99, 26, -119, 36, -76, -92)
    poly(shadow, -87, -165, -38, -95, -52, -47, 15, -55, -107, 13)
    line(37, -203, 76, 23, W, 5)
    line(-107, 17, 93, 6, K, 9)
    tr(0, -323, 0.59, -18 if run else 4 * sin(q))
    head(t, boy, 1, 0, 1.6)
    end()
    poly(shadow, -107, -243, -94, -302, 0, -282, 53, -247, 38, -207, -42, -236)
    poly(coat, -112, -242, -95, -302, -37, -285, 13, -244, -64, -255)
    line(-88, -296, -22, -271, W, 5)
    if not boy:
        for i in range(2):
            pts = []
            for k in range(32):
                pts.extend(
                    [
                        -64 - k * 10,
                        -275
                        + k * (0.4 + i * 0.85)
                        + sin(k * 0.27 - t * 8 + i) * k * 1.1,
                    ]
                )
            poly(
                R if i == 0 else D,
                *pts,
                *[
                    v
                    for k in reversed(range(32))
                    for v in (pts[2 * k], pts[2 * k + 1] + 22 - k * 0.35)
                ]
            )
    arm(False)
    end()
    end()


def train(t, x, empty=False):
    sky(t)
    sun(897, 248, 160, t)
    town(t, t * 230, 42)
    tr(x, 0)
    for i in range(-1, 4):
        a = 650 * i
        rect(a, 0, 72, 620, K)
        rect(a + 54, 80, 28, 436, B)
        poly("54eafffe", a + 137, 83, a + 228, 83, a + 530, 492, a + 447, 492)
        rect(a, 467, 655, 266, K)
        rect(a, 535, 649, 105, B)
        rect(a, 535, 649, 5, "547088")
        for k in range(4):
            rect(a + k * 165, 535, 2, 150, K)
        for k in [131, 432]:
            tr(a + k, 62, 1, 7 * sin(t * 3 + i))
            rect(-6, 0, 12, 73, K)
            o(0, 95, 29, K, 10)
            end()
        txt(a + 109, 445, "S U N R I S E     /     0 0", 14, W)
    end()
    rect(0, 0, 1280, 82, K)
    rect(0, 65, 1280, 4, W)
    rect(0, 644, 1280, 16, "527692")


def sea(t):
    grad(-200, -100, 1750, 532, "d1f6f9", W)
    grad(-200, 432, 1750, 560, "91b7c4", B)
    rng = random.Random(222)
    for j in range(176):
        y = rng.randrange(433, 811)
        x = rng.randrange(-110, 1370)
        line(
            x + 22 * sin(j + t * 2),
            y,
            x + 60 + 58 * sin(t + j),
            y,
            "98fffddd",
            1 + (y - 430) / 107,
        )


def title(t, u):
    tr(640, 361, 1 + 0.025 * u)
    for i, ch in enumerate("第零次日出"):
        v = smooth(u * 6 - i * 0.36)
        tr((i - 2) * 154, (1 - v) * (100 if i % 2 else -100), 0.8 + v * 0.2)
        if v > 0:
            if i == 3:
                rect(-48, -80, 96, 126, W)
                rect(-31, -76, 62, 116, K)
                rect(-32, -23, 65, 4, W)
                o(0, -20, 31, R, 2)
                line(0, -103, 0, 65, R, 2)
            elif i == 4:
                poly(W, -9, -97, 16, -99, 7, 47, -9, 47)
                for side in [1, -1]:
                    tr(0, 0, side, 0, 1)
                    rect(0, -29, 56, 4, W)
                    rect(40, -76, 16, 58, W)
                    rect(0, 36, 67, 5, W)
                    rect(51, -8, 16, 59, W)
                    end()
            else:
                txt(0, 42, ch, 151, W, True, 1)
            rect(-69, 3, 138, 5, K)
        end()
    line(-375, 79, 375, 79, R, 2)
    txt(0, 116, "S  U  N  R  I  S  E       /       Z  E  R  O", 22, W, True)
    o(0, -124, 24, R, 6)
    line(0, -164, 0, -86, W, 2)
    end()


def note(t, u):
    tr(642, 345, 1.1, 7 * sin(t * 2))
    rect(-293, -179, 590, 372, K)
    rect(-300, -189, 590, 370, W)
    for i in range(8):
        line(-260, i * 36 - 109, 254, i * 36 - 109, "ccbeb1", 1)
    txt(-251, -134, "2099    /    12    /    31", 18, D)
    o(213, -133, 27, R, 3)
    line(213, -172, 213, -98, R)
    st = "如果明天你还记得我" if t < 60 else "请别让太阳升起。"
    txt(-240, 25, st[: min(len(st), int(17 * u))], 48, K, False, 1)
    if u > 0.54:
        txt(93, 116, "—— 零", 31, D, False, 1)
    tr(-365, 174, 1.65, -48)
    hand()
    end()
    end()


def ring(t, u):
    tr(640, 345, 0.78 + u * 1.69, 17 * u - 14)
    for j in range(6):
        r = 228 + j * 51
        oval(0, 0, r, r * 0.48, B if j % 2 else K, 20)
        oval(0, -9, r, r * 0.48, "77a8b6", 3)
        for k in range(52):
            a = k * pi / 26 + 0.11 * t * (1 if j % 2 else -1)
            x = r * cos(a)
            y = 0.48 * r * sin(a)
            rect(x, y - 12, 6, 22, W if k % 3 else R)
    end()


def rush(t, offset):
    for i in range(12):
        tr(640, 360, 1, i * 30 + t * 3)
        r = 270 + (i * 135 + offset) % 520
        line(r, 0, r + 250, 0, W if i % 2 else R, 3)
        end()


# beat offsets at 150 BPM
shots = """0 醒
5 倒映
8 天轨
12 穿云
16 片名
24 通勤
28 人群
32 岑昼
37 吊环
40 玻璃
44 逆行
49 擦肩
53 遮挡
56 楼顶
61 风
66 信
70 印章
72 课桌
74 车轮
76 蜡烛
78 缺口
80 车轮
81 印章
82 课桌
83 倒映
84 缺口
86 裂变
88 零
94 唇
96 起跑
100 足音
104 追
108 疾风
112 折城
116 尽头
119 腾空
123 翻转
128 失重
132 反坠
136 平行
140 指尖
144 瞳
146 群像
148 天轨
150 裂变
152 群像
153 瞳
154 车轮
155 印章
156 神经
158 白
160 海
166 余温
170 回首
174 红线
176 破晓
180 拉扯
184 断层
188 熄灯
192 触
196 崩
198 信
199 课桌
200 擦肩
201 蜡烛
202 岑昼
203 零
204 逆行
206 黑
208 日出
212 独坐
216 终题
221 再见"""
timeline = [(int(b) * 12, n) for b, n in (r.split() for r in shots.splitlines())] + [
    (2700, "")
]


def memory(t, n, u):
    c.clear(col(R if n in ["裂变", "缺口"] else "f1e5ca"))
    tr(
        640,
        360,
        (1 + u * 0.25) if t < 32 else 1.7 - 0.5 * smooth(u),
        6 - 12 * u if t < 32 else -22 + 33 * u,
    )
    if n == "课桌":
        for j in range(3):
            for i in range(5):
                tr((i - 2) * 312 - 51 * j, 242 * (j - 1))
                rect(-104, -70, 220, 168, K)
                rect(-112, -82, 220, 161, "cdab7d")
                rect(-87, 93, 166, 38, K)
                if i == 2 and j == 1:
                    rect(-65, -53, 130, 94, W)
                    o(0, 0, 31, R)
                end()
    elif n == "车轮":
        for x in [-266, 266]:
            tr(x, 80, 0.85, 200 * u)
            o(0, 0, 208, K, 14)
            o(0, 0, 187, B, 3)
            for j in range(30):
                line(0, 0, 0, 190, B, 1.5)
                c.rotate(12)
            end()
        P(
            "M-266 80 L-75 -125 L158 -125 L-20 80 L-266 80 M-129 -202 L-20 80 M266 80 L120 -217 L201 -217 M-184 -202 L-68 -202",
            R,
            16,
        )
    elif n == "蜡烛":
        if t > 60:
            c.clear(col(B))
        rect(-400, 134, 800, 310, W)
        rect(-20, -82, 40, 225, R)
        tr(0, -97, 1, sin(t * 12) * 15)
        P("M0 0 Q-71 -10 5 -144 Q-6 -101 24 -70 Q58 -11 0 0", Y)
        o(0, -36, 19, W)
        end()
    elif n == "缺口":
        rect(-328, -237, 656, 502, W)
        rect(-302, -210, 604, 390, K)
        tr(-135, 3, 0.53)
        bust(t)
        end()
        o(124, -12, 132, W)
        line(126, -182, 126, 189, R, 5)
    elif n == "印章":
        sun(0, 0, 236, t, True)
        txt(0, 39, "零", 139, W, True, 1)
    elif n == "裂变":
        for i in range(42):
            c.rotate(360 / 42)
            poly(K, -8, 35 + 80 * u, 25, 831, -50, 830)
        o(0, 0, 118, W)
        o(0, 0, 62, K)
    end()


def thread(t, y, amp=60):
    prev = (-20, y)
    for i in range(1, 70):
        nxt = (i * 20, y + amp * sin(t * 5 + i * 0.14) * sin(i * 0.049))
        line(*prev, *nxt, R, 4)
        prev = nxt


def face(t, u, boy=False):
    hair = W if boy else K
    sh = "97bac6" if boy else B
    tr(640, 327, 2.65 + 0.59 * u, -7 + 10 * smooth(u))
    oval(0, -4, 148, 175, hair)
    poly(H, -45, 88, 44, 96, 55, 177, -60, 177)
    for h in [1, -1]:
        tr(0, 0, h, 0, 1)
        poly(B if boy else R, 0, 212, 0, 163, 84, 99, 191, 156, 242, 241)
        poly(K, 1, 187, 74, 116, 44, 163)
        oval(105, 12, 20, 33, H)
        if not boy:
            o(122, 16, 27, B)
            o(122, 16, 19, A, 2)
            o(122, 16, 12, R)
        end()
    P(
        "M-106 -52 Q-104 32 -80 60 Q-56 88 0 116 Q54 92 82 58 Q104 26 102 -69 L34 -127 L-69 -117Z",
        F,
    )
    poly("ebaa96", -106, -69, -88, 32, -55, 80, -80, 61, -103, 23)
    poly(H, 0, 16, -6, 36, 3, 37)
    line(-17, 63, 12, 62, D, 2)
    line(-5, 69, 5, 69, W, 1.5)
    for h in [1, -1]:
        tr(48 * h, -6, -h * 0.72, 6 * h, 0.72)
        eye(t, smooth(u * 3) if not boy else 1, boy)
        end()
        tr(0, 0, h, 0, 1)
        P(
            "M-12 -153 Q148 -188 146 4 L119 -50 Q129 82 79 107 Q107 9 78 -72 L82 -28 L42 -91 Q44 -65 58 -39 L15 -84 L-11 -117",
            hair,
        )
        P("M4 -143 Q102 -169 126 -59 Q92 -110 44 -112 L57 -122", sh)
        P("M12 -153 Q94 -162 129 -87", W, 1.5)
        end()
    for j in range(5):
        tr(-60 + j * 28, -120, 0.84, 12 * sin(4 * t + j) + 5 * j - 8)
        P("M-36 -26 L-10 20 Q-15 57 4 126 Q7 66 27 4 L24 -24", hair)
        end()
    if not boy:
        line(-125, -47, -63, -86, R, 5)
        line(-113, -44, -86, -61, W, 3)
        for j in [0, 1]:
            y = 18 + 127 * max(0, u * 1.65 - 0.54 - j * 0.41) ** 2
            oval(64 - 128 * j, y, 3, 7, A)
            o(64 - 128 * j, y - 3, 1.5, W)
    else:
        rect(-97, -37, 82, 51, K)
        line(-93, -14, -19, -14, R, 1)
    end()


def tunnel(t, u):
    tr(640, 362, 1.5, 42 * cos(u * pi))
    for i in range(31, 0, -1):
        z = i + 1 - (t * 8) % 1
        scale = 1 / z
        tr(0, 0, scale)
        for h in [-1, 1]:
            tr(0, 0, h, 0, 1)
            rect(470, -520, 27, 1062, "425a71")
            rect(0, -531, 490, 14, B)
            rect(0, 520, 490, 22, B)
            poly(
                "4d94ab",
                319,
                -512,
                378,
                -512,
                378 * z / (z + 1),
                -512 * z / (z + 1),
                319 * z / (z + 1),
                -512 * z / (z + 1),
            )
            rect(464, -101, 23, 166, R if (i - int(t * 8)) % 4 else W)
            end()
        end()
    for h in [-1, 1]:
        tr(0, 0, h, 0, 1)
        poly(B, 0, 0, 848, 691, 864, 761)
        poly(W, 0, 0, 477, 736, 448, 740)
        end()
    sun(0, 0, 23 + u**6 * 440, t, True)
    end()


def picture(f):
    i = max(j for j, (a, n) in enumerate(timeline) if a <= f)
    a, n = timeline[i]
    b = timeline[i + 1][0]
    u = (f - a) / (b - a)
    t = f / 30
    v = smooth(u)
    q = 2 * pi * f / 24
    blink = smooth(abs((t + 0.68) % 2.73 - 1.35) * 10)
    c.clear(col(K))
    tr()
    if n == "断层" or (n == "天轨" and t > 40):
        tunnel(t, u)
    elif n == "拉扯" or (n == "零" and t > 70) or (n == "岑昼" and t > 70):
        sky(t, True)
        face(t, u, n == "零")
        if n == "拉扯":
            thread(t, 474, 83 * (1 - v))
    elif n in ["醒", "倒映", "瞳"]:
        c.clear(col(F))
        tr(620, 388, 11 + v * 2 if n != "倒映" else 22 + u * 30, -7)
        eye(t, smooth(2 * u) if n == "醒" else 1, n == "瞳")
        end()
        if n == "醒":
            rect(0, 0, 1280, 720, "%02x" % int(255 * (1 - smooth(u * 2))) + K)
        if n == "倒映":
            rect(0, 0, 1280, 720, "%02x" % int(255 * smooth((u - 0.65) * 3)) + K)
    elif n in ["天轨", "穿云", "折城", "熄灯", "断层", "破晓"]:
        sky(t, n in ["破晓", "断层"])
        if n == "天轨":
            sun(640, 345, 125 + u * 90, t, True)
            ring(t, u if t < 20 else 1 - u)
        elif n == "穿云":
            tr(640, 360, 0.85 + u * 0.53, -14 + 17 * u)
            tr(-640, -360 - u * 133)
            sun(705, 188, 177, t)
            town(t, u * 135, 90)
            wires(t * 511, 380)
            end()
            end()
        elif n == "折城":
            for h in [1, -1]:
                tr(640, 360, 1, 15 * v, h)
                tr(-640, 0)
                town(t, t * 520, -120 + u * 92)
                end()
                end()
            sun(640, 360, 135, t, True)
        else:
            sun(640, 226, 200, t, n != "破晓")
            town(t, 110 * u, 90)
            if n == "熄灯":
                for j in range(22):
                    rect(j * 60, 740 - 630 * smooth(u * 2 - j * 0.05), 61, 780, K)
            else:
                for j in range(12):
                    tr(640, 337, 1, j * 30)
                    poly(K, 0, 30 + u * 70, -9 - u * 58, 890, 26, 832)
                    end()
                tr(620, 448, 0.62 + u * 0.16, -33)
                person(t, False, "fly")
                end()
    elif n in ["片名", "终题"]:
        if n == "片名":
            sun(640, 360, 313 - 65 * v, t, True)
            rect(0, 0, 1280, 720, "85091322")
        title(t, u if n == "片名" else 1)
    elif n in ["通勤", "人群", "吊环", "玻璃", "逆行", "擦肩", "遮挡", "独坐", "再见"]:
        train(t, -t * 63)
        if n == "吊环":
            tr(637, -90, 2.4, 12 * sin(t * 3))
            rect(-6, 0, 12, 145, K)
            o(0, 180, 39, K, 10)
            end()
        elif n in ["独坐", "再见"]:
            if n == "再见":
                tr(830, 283, -1.12, 0, 1.12)
                bust(t, True, 1 - smooth(1 - abs(u - 0.64) * 7))
                end()
                rect(0, 0, 1280, 720, "443576a1")
                poly("58ffffff", 411, 81, 628, 81, 1078, 682, 810, 682)
            else:
                tr(395, 573, 0.84)
                person(t, False, "sit")
                end()
        elif n == "玻璃":
            tr(35 + u * 188, 850, 5, -56)
            hand(F, -u * 3)
            end()
            poly("62ceffff", 330, 81, 580, 81, 1055, 617, 785, 617)
        else:
            if n in ["逆行", "擦肩", "遮挡"]:
                tr(
                    1220 - 850 * u if n != "擦肩" else 560 - 800 * u,
                    300,
                    -1.36,
                    0,
                    1.36,
                )
                bust(t, True)
                end()
                rect(0, 0, 1280, 720, "553590b5")
            tr(312 + u * 391, 293 + 10 * sin(11 * t), 1.61)
            bust(t, False, blink)
            end()
            if n in ["通勤", "人群", "遮挡"]:
                for j in range(4):
                    x = (j * 582 - t * 522) % 2220 - 400
                    tr(x, 230 + 30 * sin(j + t), 1.72)
                    oval(0, 0, 88, 118, K)
                    poly(K, -125, 364, -108, 135, -33, 73, 44, 64, 127, 133, 170, 362)
                    if n == "人群":
                        rect(-91, -35, 182, 50, R)
                        txt(0, 0, "已注销", 26, W, True)
                    end()
    elif n in ["岑昼", "风", "零", "唇", "疾风", "回首", "余温"]:
        boy = n in ["零", "唇", "余温"]
        if n in ["回首", "余温"]:
            sea(t)
        else:
            sky(t, boy)
            sun(304 if boy else 922, 315, 241, t, not boy)
        z = {
            "岑昼": 1.82,
            "风": 2.7,
            "零": 1.97,
            "唇": 6,
            "疾风": 2.12,
            "回首": 1.66,
            "余温": 1.95,
        }[n] + u * 0.19
        tr(
            905 if boy else 432,
            317 if n != "唇" else 77,
            -z if boy else z,
            6 * sin(t * 15) if n == "疾风" else 0,
            z,
        )
        bust(
            t,
            boy,
            smooth(u * 3) if n == "回首" else blink,
            abs(sin(10 * t)) if boy else 0,
            12 - 27 * v if n == "回首" else 0,
        )
        end()
        if n == "唇":
            thread(t, 392, 12)
        if n == "疾风":
            rush(t, t * 846)
    elif n in ["楼顶", "起跑", "足音", "追", "尽头"]:
        sky(t)
        sun(880 - 150 * u, 183, 168, t)
        town(t, t * 436 if n != "楼顶" else 0, 64)
        close = n == "足音"
        still = n == "楼顶"
        if not close:
            wires(t * 570, 199)
        y = 627
        rect(-50, y, 920 if n == "尽头" else 1400, 187, K)
        rect(-50, y, 921 if n == "尽头" else 1400, 7, Y)
        for j in range(7):
            x = j * 260 - (t * 765) % 260
            if not still and n != "尽头":
                poly(B, x, 649, x + 39, 649, x - 22, 730, x - 68, 730)
        tr(
            300 + u * 602 if n in ["起跑", "尽头"] else 602,
            y - (387 * (1.48 if close else 0.69)),
            1.48 if close else 0.69,
        )
        person(t, False, "stand" if still else "run", q)
        end()
        if n == "追":
            rect(1300 - u * 1700, 0, 112, 720, K)
    elif n == "信":
        sky(t)
        note(t, u)
    elif n in ["课桌", "车轮", "蜡烛", "缺口", "印章", "裂变"]:
        memory(t, n, u)
    elif n in ["腾空", "翻转", "失重", "反坠", "平行"]:
        sky(t, n in ["翻转", "反坠"])
        sun(640, 333, 292, t, n == "平行")
        tr(640, 360, 1, 180 * v if n == "翻转" else 158 if n == "反坠" else -23)
        tr(-640, -360)
        town(t, t * 107, 239)
        end()
        end()
        for boy in ([True, False] if n == "平行" else [n in ["失重", "反坠"]]):
            x = (
                640 + (1 if boy else -1) * (255 - u * 98)
                if n == "平行"
                else 300 + u * 620
            )
            tr(
                x,
                414 - 192 * sin(pi * u) if n == "腾空" else 322 + 80 * u,
                0.55 if n == "平行" else 0.85,
                (180 if boy else 0) + (44 if n == "平行" else 23 + u * 106),
            )
            person(t, boy, "fly")
            end()
        rush(t, 600 * t)
    elif n in ["指尖", "红线", "拉扯", "触", "崩"]:
        if n == "红线":
            sea(t)
        else:
            sun(640, 357, 232 + 80 * u, t, True)
        d = 160 * (1 - v) + (2 if n == "触" else 27) if n != "崩" else 2 + 390 * v
        if n != "崩":
            thread(t, 344, 74 * (1 - v))
        for h in [-1, 1]:
            (
                tr(640 - h * (391 + d), 367, 2.7, 0, h * 2.7)
                if h == 1
                else tr(640 + 391 + d, 342, -2.7, 0, -2.7)
            )
            hand(F if h == 1 else "93bec9", 1 - v)
            end()
        if n == "崩":
            for j in range(44):
                tr(640, 353, 1, j * 8.19)
                poly(
                    W if j % 3 else R,
                    10 + u * j * 17,
                    0,
                    49 + u * j * 17,
                    12,
                    85 + u * j * 17,
                    1,
                )
                end()
        if n == "触":
            o(640, 347, 24 * v, Y)
            o(640, 347, 13 * v, W)
    elif n == "群像":
        c.clear(col(W))
        tr(640, 360, 1, 23 * u)
        for j in range(28):
            c.rotate(360 / 28)
            tr(0, -287, 0.41)
            head(t, j % 2)
            end()
        sun(0, 0, 191, t, True)
        end()
    elif n == "神经":
        for j in range(28):
            thread(t + j * 0.16, j * 26, 150 * sin(u * 3))
        o(640, 360, 73 + u * 304, W)
    elif n == "白":
        c.clear(col(W))
    elif n in ["海", "日出"]:
        sea(t)
        o(640, 433 - 180 * v if n == "日出" else 356, 133, R)
        rect(0, 432, 1280, 67, "a4afccd2")
        if n == "海":
            for h in [-1, 1]:
                tr(640 + h * 63, 438, h * 0.53, 0, 0.53)
                person(t, h == 1, "sit")
                end()
        else:
            for j in range(42):
                line(
                    640 - j * 1.7,
                    438 + j * 6,
                    640 + j * 1.7,
                    438 + j * 6,
                    "99ffe6aa",
                    3,
                )
    end()
    # glints on the window, windblown paper and silhouettes
    if n in ("玻璃", "逆行", "擦肩", "再见", "独坐", "通勤"):
        for j in range(58):
            x = (j * 267 - 74 * t) % 1300
            y = 85 + (j * 321 + t * (125 + j % 7 * 21)) % 370
            line(x, y, x - 6, y + 16, "84d6ffff", 1.3)
            o(x - 6, y + 16, 1.8, "b5efffff")
        x = (f * 29) % 2290 - 400
        poly("3660cfdc", x, 75, x + 127, 75, x - 236, 644, x - 348, 644)
    if n in ("楼顶", "日出", "风", "海"):
        for j in range(12):
            x = (j * 92 + 123 * t) % 1730 - 200
            y = 136 + 47 * sin(j * 3 + 1) + 14 * sin(j + 2 * t)
            if n == "风":
                x += 367
            tr(x, y, 0.55 + j * 0.06, -13)
            z = sin(10 * t + j) * 13
            poly(K, -17, z, -6, z * 0.55 - 4, 0, 0, 11, z * 0.65 - 4, 20, z, 0, 4)
            end()
    if n in (
        "追",
        "起跑",
        "疾风",
        "破晓",
        "反坠",
        "尽头",
        "翻转",
        "腾空",
        "平行",
        "失重",
    ):
        for j in range(21):
            x = (j * 179 - t * (312 + j * 34)) % 1710 - 200
            y = (j * 237 + 56 * sin(j + t * 4)) % 780 - 30
            tr(x, y, 0.32 + (j % 7) * 0.24, t * 175 + j * 37)
            poly(W if j % 4 else R, -15, -7, 5, -6, 18, 6, -8, 5)
            end()
    if n in ("回首", "零", "风", "岑昼", "余温", "疾风"):
        x = (f - a) * 33 - 428
        poly("22fff7ca", x, 0, x + 256, 0, x - 129, 720, x - 380, 720)
    if n in ("海", "日出"):
        for j in range(7):
            k = (u + j / 7) % 1
            oval(
                640, 494, 220 * k + 110, 14 + 51 * k, "%02x" % int(186 * (1 - k)) + W, 2
            )
    if n in ("拉扯", "红线"):
        for j in range(3):
            thread(t + j, 337 + j * 12, 157 * (1 - v))
    if n == "醒":
        poly(K, 0, 0, 1280, 0, 1280, 560 * (1 - v), 0, 330 * (1 - v))
        poly(K, 0, 720, 1280, 720, 1280, 720 - 147 * (1 - v), 0, 720 - 380 * (1 - v))
    if n in (
        "片名",
        "独坐",
        "海",
        "岑昼",
        "群像",
        "玻璃",
        "楼顶",
        "裂变",
        "失重",
        "余温",
        "风",
    ):
        for x in [36, 1244]:
            for y in [38, 682]:
                line(x - 7, y, x + 7, y, W, 1)
                line(x, y - 7, x, y + 7, W, 1)
    # credits
    for start, cn, en in [
        (9.6, "原作  ·  監督", "CODEX"),
        (17.6, "人物设计", "CODEX"),
        (22.4, "美术设计", "CODEX"),
        (28.8, "主题曲", "A DAY WITHOUT YOU"),
        (38.4, "作曲  ·  编曲", "CODEX"),
        (51.2, "原画  ·  摄影", "CODEX"),
        (64, "乐器采样", "FLUID R3   /   FRANK WEN"),
        (75.2, "动画制作", "CODEX"),
    ]:
        if start <= t < start + 2.34:
            w = smooth((t - start) * 4) * smooth((start + 2.34 - t) * 5)
            x = 73 - (1 - w) * 355
            rect(x, 539, 303, 88, "e0091224")
            rect(x, 539, 5, 88, R)
            txt(x + 23, 571, cn, 17, "a7cddb")
            txt(x + 23, 605, en, 21, W)
    if n == "再见":
        rect(0, 0, 1280, 720, "%02x" % int(255 * smooth((u - 0.86) * 8)) + K)


def frame(f, w):
    global c
    h = w * 9 // 16
    sf = s.Surface(w, h)
    c = sf.getCanvas()
    c.scale(w / 1280, w / 1280)
    picture(f)
    return sf.makeImageSnapshot()
