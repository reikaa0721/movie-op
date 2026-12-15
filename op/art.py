from . import film as g
import skia as s


def poster():
    surf = s.Surface(1920, 1080)
    g.c = surf.getCanvas()
    g.c.scale(1.5, 1.5)
    g.sky(8)
    g.sun(574, 281, 232, 3, True)
    g.town(3, 170, 145)
    g.wires(162, 502)
    g.tr(903, 362, -1.93, 0, 1.93)
    g.bust(3, False, 1, 0, 5)
    g.end()
    g.grad(0, 481, 1280, 239, "00071324", "c6071324")
    g.rect(0, 0, 460, 720, "27091324")
    surf.makeImageSnapshot().save("site/poster.jpg", s.kJPEG, 95)
    for name, f in [
        ("zero", 1082),
        ("girl", 2186),
        ("city", 131),
        ("sea", 1935),
        ("title", 260),
        ("jump", 1440),
    ]:
        g.frame(f, 960).save("site/" + name + ".jpg", s.kJPEG, 93)


if __name__ == "__main__":
    poster()
