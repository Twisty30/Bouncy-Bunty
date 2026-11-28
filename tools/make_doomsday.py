"""Draws the DOOMSDAY costume for the Bear Shop: a hooded, iron-masked bear in a green cloak.

The art is drawn at twice the bear's resolution (one costume pixel = half a bear pixel), so
it can hold more detail. The game still draws the bear's own 32 x 32 frames; the costume
shader (costume.gdshader) swaps in these pixels, which keeps the size, squash and stretch,
hats and afterimages exactly as they are for the plain bear.

Writes, next to the bear sprites in the project root:
  doomsday-walk.png   256 x 64, four walk frames (little-bear-walk.png's layout at 2x)
  doomsday-idle.png   64 x 64 (little-bear-idle.png's layout at 2x)
  art/doomsday.svg    the idle pose as an SVG (art/ is ignored by Godot)

    python tools/make_doomsday.py
"""
import os
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

PALETTE = {
    "w": (255, 255, 255),   # outline, eye glints
    "K": (12, 20, 14),      # darkest green
    "D": (30, 58, 36),      # cloak shadow
    "G": (55, 102, 61),     # cloak
    "L": (84, 140, 88),     # cloak highlight
    "a": (60, 58, 62),      # iron, darkest
    "s": (88, 86, 92),      # iron, dark
    "m": (150, 147, 152),   # iron
    "h": (196, 194, 200),   # iron, light
    "k": (4, 4, 6),         # eyes
    "y": (226, 178, 52),    # gold
    "Y": (160, 112, 30),    # gold, dark
    "o": (246, 214, 110),   # gold, light
    "b": (92, 50, 24),      # belt
    "B": (140, 80, 40),     # belt, light
}

# 43 x 47, facing right like Bunty. Traced from the reference picture, then cleaned by hand.
ART = [
    "............wwwwwww........................",
    "............wwwwwww.......wwwww............",
    ".........wwwKKKKKKDwwwwwwwwKKKKw...........",
    ".........wwwDDGGGGGwwwwwwwDKKKKwww.........",
    ".......wwKKKDGGGGGGKKKKDDGGGDDDDKww........",
    "......wwKDDGGGGGGGGGGGGGGGGGGGDDKww........",
    ".....wwwKDDGGGGGGGGGGGGGGGGGGGGDDDKww......",
    "...wwKKKDGGDKDDDDDGGGGGGGGDDGGGGGDKww......",
    "...wwKKDGDDKDDGGGGGGGGGGGKKKKKGGGGDKKww....",
    "...wwKDDGDDKDDGGGGGGGGGGKKKKKKGGGGDKKww....",
    "...wwKDDDKKDGGGGGGGGGGKKaaaaaaKKKGDKKww....",
    "...wwKDDKDDDGGGGGGGDKKassssssaaaDKDKKww....",
    "...wwKDDKDDGGGGGGGGKKKassssssaaaaKDKKww....",
    "...wwKDKKGGGGGGGKKKssmmmmmmmssssaKDDDww....",
    "....wwKKDGGGGGGKKssmmmmmmmmmsmmmsaKDDww....",
    "....wwKKDGGGGGDKDsmmmmmmmmmmsmmmssKDDww....",
    "....wwKKDGGGGDKKsmmmmmmmmmmmsmmmmsKDDww....",
    "....wwKKDGGGGKKsmKkkwwammmmmskkkwwKDDww....",
    "....wwKKGGGGKKKmmKkkwwaaaaaaskkkwwKDDww....",
    "....wwKKGGGGKaammKkkkkasmmmmskkkkkKDDww....",
    "....wwKKGGGDKssmmkkkkkammmmmmskkkkKKDKKw...",
    "...wwKGGGGGKassmmmmmmmmmaaaaammmmmKKDKKw...",
    "...wwKGGGGGDKaaaasmmmmmmssssmsmmsaKKDKKw...",
    "...wwKDDGGGGKKKaassmmmsmssssmammsaKKDKKw...",
    "...wwKDDDGGGGKKKKKsmmmamssssmamsaKKKDKKw...",
    "...wwKDDDDGGGGGKKKsmsmamssssmamsKKKDDKKw...",
    ".....wKKKKKGGGGKKKKKKssssssssssKKKDKKww....",
    "......wwKKKDDDGGGGDKKKssssssssaKDDDDKww....",
    "......wwKKKKKKKKKDDDDKKKKKKKKKKKDDKww......",
    "......wwKDDDGGGGKKKyyKKKKKKKKyyKKDDKw......",
    ".....wwKDGGGGDKKKKyYYybKKKKbyYyyDGDKw......",
    ".....wwKDGGGGKKKKKyYYyKYyyBKyYYyDGGKw......",
    "....wKKDGGGKKmmmDKKyyKDKKKDKKyyKKKGDw......",
    "....wKKDGGGKmmmsKKDKKDGGGGGGDKKKasKKKww....",
    "....wKKGGGGKmmmsKKDGGGGGGGGGGGKKsmmKKww....",
    "....wKKGGGGKsssaKKDGGGGGGGGGGGKKmmmKKww....",
    "....wKKGGGGKsssaKKDGGGGGGGGGGDKKasaKKww....",
    "...wwKGGGKKKKDDKKKKKKKyyyyyKKKKKKKKKw......",
    "..wwKDGGGKKKKKmmmmKbbbybbbybbbbKsmsKw......",
    "..wKKDGGGKKKKKmmmmKKKKyYYYyKKKKKsmsKw......",
    "..wKDDGGGKKKKKaaaaDGGGKKKKDGGGDKaaaKw......",
    "..wKGGGGKKKKKasmmsDGGGGGGKGGGGGKKKKKw......",
    "..wKDDGGKKKKKasssaDGGGGGGKKKKKKKKKKKw......",
    "...wDKKKKKKKKasmmsKKKKKKKKssmmmKKKKw.......",
    "...wwKKKwwKKKsmmmsKwwwwwKKsmmmmKKKKw.......",
    "....wwww..wwKKKKKKKwwwwwKKKKKKKKwww........",
    "...........wwwwwwwww...wwwwwwwwww..........",
]

FRAME = 64          # 2x the bear's 32 x 32 frame
LEFT = 11           # where the art sits in a frame: boots centred under the bear's middle
TOP = FRAME - len(ART)
LEFT_BOOT = (10, 19)    # columns of each boot (inclusive), lifted while walking
RIGHT_BOOT = (23, 33)
BOOT_ROWS = (40, 46)    # rows the boots (and their outline) live in


def lift(art: list, cols: tuple, by: int = 2) -> list:
    """The boot in these columns steps up off the ground."""
    rows = [list(r) for r in art]
    top, bottom = BOOT_ROWS
    for y in range(top, bottom + 1):
        for x in range(cols[0], cols[1] + 1):
            rows[y][x] = art[y + by][x] if y + by <= bottom else "."
    return ["".join(r) for r in rows]


def frame(art: list) -> Image.Image:
    img = Image.new("RGBA", (FRAME, FRAME), (0, 0, 0, 0))
    for y, row in enumerate(art):
        for x, ch in enumerate(row):
            if ch != ".":
                img.putpixel((LEFT + x, TOP + y), PALETTE[ch] + (255,))
    return img


def svg(art: list, scale: int = 10) -> str:
    rects = []
    for y, row in enumerate(art):
        x = 0
        while x < len(row):
            ch = row[x]
            n = 1
            while x + n < len(row) and row[x + n] == ch:
                n += 1
            if ch != ".":
                rects.append('<rect x="%d" y="%d" width="%d" height="1" fill="#%02x%02x%02x"/>' % ((x, y, n) + PALETTE[ch]))
            x += n
    w, h = len(art[0]), len(art)
    head = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
            'shape-rendering="crispEdges">' % (w * scale, h * scale, w, h))
    return "\n".join([head, "<title>Bouncy Bunty DOOMSDAY skin</title>"] + rects + ["</svg>", ""])


def main() -> None:
    for r in ART:
        assert len(r) == len(ART[0]), r
    walk = [ART, lift(ART, LEFT_BOOT), ART, lift(ART, RIGHT_BOOT)]
    sheet = Image.new("RGBA", (FRAME * 4, FRAME), (0, 0, 0, 0))
    for i, art in enumerate(walk):
        sheet.paste(frame(art), (i * FRAME, 0))
    sheet.save(os.path.join(ROOT, "doomsday-walk.png"))
    frame(ART).save(os.path.join(ROOT, "doomsday-idle.png"))
    with open(os.path.join(ROOT, "art", "doomsday.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg(ART))
    print("wrote doomsday-walk.png, doomsday-idle.png, art/doomsday.svg")


if __name__ == "__main__":
    main()
