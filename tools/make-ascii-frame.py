#!/usr/bin/env python3
"""Regenerate the ASCII frame of code blocks and tables from a font.

The frame is a border-image: a small SVG drawing the "+", "-" and "|"
glyphs of the text font, in a 3 x 3 grid of character cells (one advance
wide, one code line high). Run this script after changing the text font,
so that the frame keeps matching the characters typed in code blocks.

Usage:
    python3 tools/make-ascii-frame.py FONT [CSS]

    FONT  the regular face of the new font (.ttf, .otf, .woff or .woff2)
    CSS   the stylesheet to update (default: assets/css/main.css)

Requires fontTools (and brotli for .woff2 files):
    pip install fonttools brotli
"""
import re
import sys
import urllib.parse

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

CODE_LINE_HEIGHT = 1.4          # line-height of code blocks in main.css
# The SVG keeps the font coordinates in its viewBox but is declared SCALE
# times smaller: a corner of the frame is about 1ch x 1lh on screen, so a
# declared size of 1/10 of the font units is still twice the pixels of a
# 3x phone screen. Declared at full size (1800 x 4200), the image made
# Safari on iOS draw hundreds of megabytes and close long pages.
SCALE = 10
COLOURS = ("#595959", "#a8a8a8")  # frame colour in light and dark mode


def frame(font_path):
    """Return (advance, cell height, light uri, dark uri) for the font."""
    font = TTFont(font_path)
    cmap = font.getBestCmap()
    for ch in "+-|":
        if ord(ch) not in cmap:
            sys.exit(f"error: the font has no {ch!r} glyph")
    glyphs = font.getGlyphSet()
    upm = font["head"].unitsPerEm
    adv = font["hmtx"][cmap[ord("+")]][0]
    if any(font["hmtx"][cmap[ord(c)]][0] != adv for c in "-|"):
        print("warning: '+', '-' and '|' have different widths: is it a monospace font?")
    asc, desc = font["hhea"].ascent, font["hhea"].descent
    cell = round(CODE_LINE_HEIGHT * upm)
    base = round((cell - (asc - desc)) / 2 + asc)  # text baseline in a line box

    def outline(ch, col, row):
        pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
        transform = (1, 0, 0, -1, col * adv, row * cell + base)
        glyphs[cmap[ord(ch)]].draw(TransformPen(pen, transform))
        return pen.getCommands()

    path = "".join(outline(ch, c, r) for ch, c, r in [
        ("+", 0, 0), ("+", 2, 0), ("+", 0, 2), ("+", 2, 2),
        ("-", 1, 0), ("-", 1, 2), ("|", 0, 1), ("|", 2, 1)])

    def num(v):
        return f"{v:g}"

    def uri(colour):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{num(3 * adv / SCALE)}" height="{num(3 * cell / SCALE)}" '
               f'viewBox="0 0 {3 * adv} {3 * cell}"><path fill="{colour}" d="{path}"/></svg>')
        quoted = urllib.parse.quote(svg, safe=" =:/,;'").replace("%22", "'")
        return f'url("data:image/svg+xml,{quoted}")'

    return adv, cell, uri(COLOURS[0]), uri(COLOURS[1])


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    font_path = sys.argv[1]
    css_path = sys.argv[2] if len(sys.argv) == 3 else "assets/css/main.css"
    adv, cell, light, dark = frame(font_path)

    css = open(css_path, encoding="utf-8").read()
    css, n_light = re.subn(r'(\n\t--ascii-frame: )url\("data:[^)]*"\);',
                           lambda m: m.group(1) + light + ";", css, count=1)
    css, n_dark = re.subn(r'(\n\t\t--ascii-frame: )url\("data:[^)]*"\);',
                          lambda m: m.group(1) + dark + ";", css, count=1)
    css, n_slice = re.subn(r"(var\(--ascii-frame\)) [\d.]+ [\d.]+ round",
                           rf"\1 {cell / SCALE:g} {adv / SCALE:g} round", css)
    css = re.sub(r"\(\d+ units = 1ch\)", f"({adv} units = 1ch)", css)
    css = re.sub(r"\(\d+ units = 1\.4em\)", f"({cell} units = 1.4em)", css)
    if not (n_light and n_dark and n_slice):
        sys.exit(f"error: frame variables not found in {css_path}")
    open(css_path, "w", encoding="utf-8").write(css)
    print(f"{css_path}: frame regenerated (cells of {adv} x {cell} units, "
          f"{n_slice} border-image rules updated)")


if __name__ == "__main__":
    main()
