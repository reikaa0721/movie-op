from op.film import *
from PIL import Image

m = Image.new("RGB", (1200, 2025))
for i, ((a, n), (b, _)) in enumerate(zip(timeline, timeline[1:])):
    im = Image.fromarray(
        frame((a + b) // 2, 240).toarray(colorType=s.kRGBA_8888_ColorType)
    ).convert("RGB")
    m.paste(im, (i % 5 * 240, i // 5 * 135))
m.save("docs/board.jpg", quality=90)
