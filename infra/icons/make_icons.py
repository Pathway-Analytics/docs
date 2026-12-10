"""Draw the Pathway Analytics browser icons (favicon) from one master.

White "PWA" in Inter Bold on a teal tile. The teal is --pa-teal-text (#3F6B6E),
the design system's teal for fills behind white text (5.9:1 with white).
Letters are converted to outlines, so the SVG does not depend on fonts.

Run:  python3 infra/icons/make_icons.py
Needs fontTools, Inter Bold, rsvg-convert and ImageMagick (convert).
Writes assets/icons/.
"""
import os
import subprocess
import sys

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT = os.environ.get('PWA_ICON_FONT', '/usr/share/fonts/opentype/inter/Inter-Bold.otf')
TEAL = '#3F6B6E'
WHITE = '#FFFFFF'
TEXT = 'PWA'
TRACKING = -40          # font units between letters (tight tracking)
TILE = 32               # SVG master is a 32 x 32 grid
TEXT_WIDTH = 27.0       # letters fill this much of the tile width
RADIUS = 4              # tile corner radius for the browser-tab icon

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'icons')


def letter_paths():
    font = TTFont(FONT)
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    names = [cmap[ord(c)] for c in TEXT]

    # Lay the letters out in font units and measure the ink.
    x = 0
    placed = []
    bp = BoundsPen(gs)
    for i, n in enumerate(names):
        placed.append((n, x))
        gs[n].draw(TransformPen(bp, (1, 0, 0, 1, x, 0)))
        x += gs[n].width + (TRACKING if i < len(names) - 1 else 0)
    xmin, ymin, xmax, ymax = bp.bounds

    scale = TEXT_WIDTH / (xmax - xmin)
    ink_h = (ymax - ymin) * scale
    left = (TILE - TEXT_WIDTH) / 2
    baseline = (TILE + ink_h) / 2   # centre the cap height vertically

    pen = SVGPathPen(gs)
    for n, gx in placed:
        # font y is up, SVG y is down
        t = (scale, 0, 0, -scale, left + (gx - xmin) * scale, baseline + ymin * scale)
        gs[n].draw(TransformPen(pen, t))
    return pen.getCommands()


def svg(radius, path):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TILE} {TILE}">'
        f'<rect width="{TILE}" height="{TILE}" rx="{radius}" fill="{TEAL}"/>'
        f'<path fill="{WHITE}" d="{path}"/></svg>\n'
    )


GLYPHS_16 = {   # 7 rows tall, 1 px strokes
    'P': ['XX.', 'X.X', 'X.X', 'XX.', 'X..', 'X..', 'X..'],
    'W': ['X...X', 'X...X', 'X...X', 'X.X.X', 'X.X.X', 'XX.XX', 'X...X'],
    'A': ['.XX.', 'X..X', 'X..X', 'XXXX', 'X..X', 'X..X', 'X..X'],
}


def draw_16(path):
    from PIL import Image
    teal = tuple(int(TEAL[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    im = Image.new('RGBA', (16, 16), teal)
    for corner in ((0, 0), (15, 0), (0, 15), (15, 15)):
        im.putpixel(corner, (0, 0, 0, 0))
    x = 1
    for letter in TEXT:
        rows = GLYPHS_16[letter]
        for r, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'X':
                    im.putpixel((x + i, 4 + r), (255, 255, 255, 255))
        x += len(rows[0]) + 1
    im.save(path)


def run(*cmd):
    subprocess.run(cmd, check=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    path = letter_paths()

    tab = os.path.join(OUT, 'favicon.svg')
    square = os.path.join(OUT, 'icon-square.svg')   # full bleed: iOS and Android round it
    with open(tab, 'w') as f:
        f.write(svg(RADIUS, path))
    with open(square, 'w') as f:
        f.write(svg(0, path))

    # 16 px is drawn pixel by pixel: scaling the bold master blurs it at tab size.
    draw_16(os.path.join(OUT, 'favicon-16x16.png'))
    for size in (32, 48):
        run('rsvg-convert', '-w', str(size), '-h', str(size), tab,
            '-o', os.path.join(OUT, f'favicon-{size}x{size}.png'))
    run('rsvg-convert', '-w', '180', '-h', '180', square, '-o', os.path.join(OUT, 'apple-touch-icon.png'))
    for size in (192, 512):
        run('rsvg-convert', '-w', str(size), '-h', str(size), square,
            '-o', os.path.join(OUT, f'android-chrome-{size}x{size}.png'))

    run('convert', *[os.path.join(OUT, f'favicon-{s}x{s}.png') for s in (16, 32, 48)],
        os.path.join(OUT, 'favicon.ico'))
    os.remove(os.path.join(OUT, 'favicon-48x48.png'))
    print('Wrote', sorted(os.listdir(OUT)))


if __name__ == '__main__':
    sys.exit(main())
