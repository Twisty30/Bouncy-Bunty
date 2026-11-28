"""Draws the DOOMSDAY skin for the Bear Shop: a hooded, iron-masked bear in a green cloak.

Writes, next to the bear sprites in the project root:
  doomsday-walk.png   128 x 32, four walk frames (same layout as little-bear-walk.png)
  doomsday-idle.png   32 x 32 (same layout as little-bear-idle.png)
  art/doomsday.svg    the idle pose as an SVG, for previews (art/ is ignored by Godot)

The body above the legs is drawn by hand below. The legs follow the original bear's walk
cycle (read from little-bear-walk.png / little-bear-idle.png), so the step timing matches.

    python tools/make_doomsday.py
"""
import os
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

PALETTE = {
    "w": (255, 255, 255),   # outline, eye glint
    "K": (14, 26, 18),      # darkest green, inside the outline
    "D": (28, 66, 38),      # cloak shadow
    "G": (46, 104, 58),     # cloak
    "L": (70, 140, 80),     # cloak highlight
    "s": (78, 82, 92),      # iron, dark
    "m": (132, 136, 146),   # iron
    "h": (180, 184, 194),   # iron, light
    "k": (8, 8, 12),        # eyes
    "y": (232, 186, 52),    # gold clasps and buckle
    "Y": (166, 118, 26),    # dark gold
    "b": (110, 58, 30),     # belt
}

# Rows 0..15 of the body, starting at the top of the ears. Facing right, like Bunty.
#        0         1         2         3
#        01234567890123456789012345678901
BODY = [
    "...........wwww...wwww..........",
    "..........wKGGKw.wKGGKw.........",
    ".........wKGLGGKwKGGGGKw........",
    ".........wKGLGGGKGGGGGGKw.......",
    ".........wKGKKKKKKKKKKGKw.......",
    ".........wKGKshhhhhmsKGKw.......",
    ".........wKGKshhhhhhsKGKw.......",
    ".........wKGKskwhmkwsKGKw.......",
    ".........wKGKskkmhkksKGKw.......",
    ".........wKGKshmhhmhsKDKw.......",
    ".........wKGKKsmsmsmKKDKw.......",
    ".........wKGKKKsmmsKKKGKw.......",
    ".........wKGKyyKKKKyyKGKw.......",
    ".........wKDmYyYGGYyYmKw........",
    ".........wKDhmGLGGGGmhKw........",
    ".........wKDsbbyYybbsKw.........",
]

# where each frame's head sits (the bear bobs down a pixel on frames 1 and 3)
WALK_TOPS = [12, 13, 12, 13]
IDLE_TOP = 13


def legs_from(bear: Image.Image, fx: int, top: int) -> dict:
    """Bear pixels under the body, recoloured as iron legs and boots."""
    out = {}
    first = top + len(BODY)
    for y in range(first, 32):
        for x in range(32):
            r, g, b, a = bear.getpixel((fx + x, y))
            if a < 10:
                continue
            if min(r, g, b) > 240:
                out[(x, y)] = "w"
            else:
                out[(x, y)] = "s" if r < 100 else "m"
    return out


def frame(bear: Image.Image, fx: int, top: int) -> Image.Image:
    img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    px = {}
    for dy, row in enumerate(BODY):
        assert len(row) == 32, (dy, len(row))
        for x, ch in enumerate(row):
            if ch != ".":
                px[(x, top + dy)] = ch
    px.update(legs_from(bear, fx, top))
    # a short cloak hangs down the back (left) side
    bottom = top + len(BODY)
    for y in range(bottom, 31):
        px[(9, y)] = "w"
        px[(10, y)] = "K"
        if px.get((11, y), ".") in (".", "w"):
            px[(11, y)] = "D"
    for x in range(9, 12):
        if px.get((x, 31), ".") == ".":
            px[(x, 31)] = "w"
    for (x, y), ch in px.items():
        img.putpixel((x, y), PALETTE[ch] + (255,))
    return img


def svg(img: Image.Image, scale: int = 10) -> str:
    rects = []
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = img.getpixel((x, y))
            if a:
                rects.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="#{r:02x}{g:02x}{b:02x}"/>')
    w, h = img.width * scale, img.height * scale
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {img.width} {img.height}" '
            f'shape-rendering="crispEdges">\n<title>Bouncy Bunty DOOMSDAY skin</title>\n' + "\n".join(rects) + "\n</svg>\n")


def main() -> None:
    walk = Image.open(os.path.join(ROOT, "little-bear-walk.png")).convert("RGBA")
    idle = Image.open(os.path.join(ROOT, "little-bear-idle.png")).convert("RGBA")
    sheet = Image.new("RGBA", (128, 32), (0, 0, 0, 0))
    for i, top in enumerate(WALK_TOPS):
        sheet.paste(frame(walk, i * 32, top), (i * 32, 0))
    sheet.save(os.path.join(ROOT, "doomsday-walk.png"))
    still = frame(idle, 0, IDLE_TOP)
    still.save(os.path.join(ROOT, "doomsday-idle.png"))
    with open(os.path.join(ROOT, "art", "doomsday.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg(still.crop(still.getbbox())))
    print("wrote doomsday-walk.png, doomsday-idle.png, art/doomsday.svg")


if __name__ == "__main__":
    main()
