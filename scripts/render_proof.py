#!/usr/bin/env python3
"""Render the Software Workshop's three contribution diagrams.

Requires fontTools. Typography is outlined from URW Bookman Demi and Nimbus
Mono PS, provided by the urw-base35 font package. These assets contain no
network resources, scripting, or animation; the README supplies native text
captions and whole-image links to the associated merged pull requests.
"""

from pathlib import Path
import argparse
import html
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.roundingPen import RoundingPen


FONTS = {
    "display": Path("/usr/share/fonts/opentype/urw-base35/URWBookman-Demi.otf"),
    "mono": Path("/usr/share/fonts/opentype/urw-base35/NimbusMonoPS-Regular.otf"),
}

PALETTES = {
    "light": dict(paper="#F4EBDD", ink="#26251F", muted="#746C5E", brass="#B48A4A", teal="#406D64", red="#A44F38", rule="#CCBEA6", field="#F8F2E7"),
    "dark": dict(paper="#191D1B", ink="#EFE6D5", muted="#A9A394", brass="#CBA566", teal="#8BAF9B", red="#D28E73", rule="#4B5045", field="#202622"),
}

CONTENT = {
    "petl": dict(index="01", category="DATA INTEGRITY", headline="Preserve every row.", project="PETL", pr="796", color="teal", desc="Merged PETL pull request 796: preserve existing rows when appending after a partial read. The diagram shows the write position moving to the end before a new row is added."),
    "amplitude": dict(index="02", category="COMPATIBILITY", headline="Respect the runtime.", project="AMPLITUDE TYPESCRIPT", pr="2208", color="red", desc="Merged Amplitude TypeScript pull request 2208: guard DOM tracking during server-side rendering. The diagram separates browser listener setup from the server path that skips DOM work."),
    "archy": dict(index="03", category="PERFORMANCE", headline="Assemble once.", project="ARCHY", pr="840", color="brass", desc="Merged Archy pull request 840: collect call lines in a list and convert to a tuple once for each edge. The diagram shows multiple calls accumulating before a single conversion."),
}


class Canvas:
    def __init__(self, palette):
        self.p = palette
        self.fonts = {k: TTFont(v) for k, v in FONTS.items()}
        self.glyphs = {k: f.getGlyphSet() for k, f in self.fonts.items()}
        self.cmaps = {k: f.getBestCmap() for k, f in self.fonts.items()}
        self.definitions = {}

    def label(self, text, x, y, size, color=None, font="mono", anchor="start", tracking=0):
        """Outline text using reusable local glyphs, with pixel tracking."""
        f = self.fonts[font]
        scale = size / f["head"].unitsPerEm
        glyphset = self.glyphs[font]
        widths = [glyphset[self.cmaps[font].get(ord(c), ".notdef")].width * scale for c in text]
        total = sum(widths) + max(0, len(text) - 1) * tracking
        if anchor == "middle":
            x -= total / 2
        elif anchor == "end":
            x -= total
        parts = []
        cursor = 0
        for char, width in zip(text, widths):
            glyph_name = self.cmaps[font].get(ord(char), ".notdef")
            ident = f"{font[0]}{ord(char):x}"
            if ident not in self.definitions:
                pen = SVGPathPen(glyphset)
                glyphset[glyph_name].draw(RoundingPen(pen, roundFunc=lambda n: round(n, 2)))
                self.definitions[ident] = f'<path id="{ident}" d="{pen.getCommands()}"/>'
            if char != " ":
                parts.append(f'<use href="#{ident}" x="{cursor / scale:.3f}"/>')
            cursor += width + tracking
        return f'<g fill="{color or self.p["ink"]}" aria-label="{html.escape(text, quote=True)}" transform="translate({x:.2f} {y:.2f}) scale({scale:.5f} {-scale:.5f})">{"".join(parts)}</g>'

    def line(self, x1, y1, x2, y2, color=None, width=1.5, extra=""):
        return f'<path d="M{x1} {y1}H{x2}" stroke="{color or self.p["rule"]}" stroke-width="{width}" {extra}/>' if y1 == y2 else f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color or self.p["rule"]}" stroke-width="{width}" {extra}/>'

    def rect(self, x, y, w, h, color=None, fill="none", width=1.5, extra=""):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{color or self.p["rule"]}" stroke-width="{width}" {extra}/>'

    def arrow(self, path, color=None, width=2):
        return f'<path d="{path}" fill="none" stroke="{color or self.p["ink"]}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow)"/>'


def petl(c, mobile=False):
    """600 x 150 diagram: existing rows + a cursor at end + new row."""
    p = c.p
    labelsize = 21 if mobile else 18
    out = [c.label("EXISTING", 30, 22, labelsize, p["muted"]), c.label("APPEND", 420, 22, labelsize, p["muted"])]
    out += [c.rect(30, 40, 150, 88, p["teal"], p["field"])]
    for y in [57, 81, 105]:
        out += [c.line(44, y, 164, y, p["teal"], 3), c.line(44, y+5, 94, y+5, p["teal"], 1)]
    out.append(c.arrow("M198 84H365", p["teal"]))
    out.append(c.label("seek end", 280, 63, labelsize, p["muted"], anchor="middle"))
    out += [c.rect(390, 34, 170, 104, p["teal"], p["field"])]
    for y in [49, 69, 89]:
        out.append(c.line(406, y, 544, y, p["teal"], 3))
    out += [c.rect(397, 103, 156, 27, p["brass"], p["brass"], extra='fill-opacity=".16"'), c.line(408, 117, 529, 117, p["brass"], 3)]
    out += [f'<path d="M375 105L383 113L375 121" fill="none" stroke="{p["brass"]}" stroke-width="2.5"/>']
    return "".join(out)


def amplitude(c, mobile=False):
    """600 x 150 diagram: a capability guard selects runtime behavior."""
    p = c.p
    labels = 21 if mobile else 18
    out = [c.rect(22, 49, 102, 54, p["ink"], p["field"]), c.label("SETUP", 73, 83, labels, anchor="middle")]
    out += [c.line(124, 76, 191, 76, p["ink"], 2)]
    out += [f'<path d="M223 44L255 76L223 108L191 76Z" fill="{p["field"]}" stroke="{p["red"]}" stroke-width="2"/>']
    out.append(c.label("?", 223, 87, 30, p["red"], anchor="middle"))
    out.append(c.label("DOM", 223, 137, labels, p["muted"], anchor="middle"))
    out += [c.arrow("M255 76H290V34H341", p["teal"]), c.arrow("M255 76H290V114H341", p["brass"])]
    out += [c.rect(357, 11, 204, 46, p["teal"], p["field"]), c.rect(357, 91, 204, 46, p["brass"], p["field"])]
    out += [c.line(369, 25, 385, 25, p["teal"], 2), c.line(369, 34, 385, 34, p["teal"], 2), c.line(369, 43, 385, 43, p["teal"], 2)]
    out += [c.label("LISTENERS", 470, 40, labels, p["teal"], anchor="middle"), c.label("SKIP DOM", 470, 120, labels, p["brass"], anchor="middle")]
    out += [f'<path d="M368 108L376 116L386 103" fill="none" stroke="{p["brass"]}" stroke-width="2"/>']
    return "".join(out)


def archy(c, mobile=False):
    """600 x 150 diagram: inputs accumulate then convert once per edge."""
    p = c.p
    labels = 21 if mobile else 18
    out = [c.label("CALLS", 28, 22, labels, p["muted"]), c.label("LIST", 259, 22, labels, p["muted"], anchor="middle"), c.label("TUPLE", 489, 22, labels, p["muted"], anchor="middle")]
    for y in [43, 77, 111]:
        out += [c.rect(28, y, 78, 20, p["rule"], p["field"]), c.line(41, y+10, 93, y+10, p["muted"], 2)]
        out.append(f'<path d="M106 {y+10}H139L176 87H202" fill="none" stroke="{p["muted"]}" stroke-width="1.5"/>')
    out += [c.rect(213, 42, 92, 92, p["teal"], p["field"])]
    for y in [60, 87, 114]:
        out.append(c.line(229, y, 289, y, p["teal"], 4))
    out.append(c.arrow("M322 87H409", p["brass"]))
    out.append(c.label("once", 365, 64, labels, p["muted"], anchor="middle"))
    out += [f'<path d="M441 55H429V119H441M549 55H561V119H549" fill="none" stroke="{p["brass"]}" stroke-width="3"/>']
    for x in [447, 480, 513]:
        out.append(c.rect(x, 69, 23, 36, p["brass"], p["brass"], extra='fill-opacity=".14"'))
    return "".join(out)


DIAGRAMS = dict(petl=petl, amplitude=amplitude, archy=archy)


def render(kind, theme, mobile=False):
    info = CONTENT[kind]
    p = PALETTES[theme]
    c = Canvas(p)
    w, h = (600, 270) if mobile else (1200, 210)
    accent = p[info["color"]]
    output = [c.rect(1, 1, w-2, h-2, p["rule"], p["paper"], 1.5)]
    output += [f'<path d="M1 1H7V{h-1}H1Z" fill="{accent}"/>']
    # A ruled diagram field and registration ticks add a technical-publication
    # cadence without introducing arbitrary labels or false measurements.
    if mobile:
        output.append(c.line(28, 133, w-28, 133, p["rule"], 1))
        output.append(c.label(f'{info["index"]} / {info["category"]}', 28, 34, 18, p["muted"], tracking=.7))
        output.append(c.label(info["headline"], 28, 84, 39, font="display"))
        output.append(c.label(f'{info["project"]}  #{info["pr"]}', 28, 115, 20, p["muted"]))
        output.append(c.rect(448, 17, 124, 29, accent, p["field"], 1.2))
        output.append(c.label("MERGED", 510, 38, 19, accent, anchor="middle", tracking=.5))
        output.append(f'<g transform="translate(20 140) scale(.94 .84)">{DIAGRAMS[kind](c, True)}</g>')
    else:
        output.append(c.line(574, 29, 574, 181, p["rule"], 1))
        output.append(c.label(f'{info["index"]} / {info["category"]}', 32, 35, 18, p["muted"], tracking=1))
        output.append(c.label(info["headline"], 32, 94, 41, font="display"))
        output.append(c.label(info["project"], 32, 137, 22, p["ink"]))
        output.append(c.label(f'PR #{info["pr"]}', 32, 180, 18, p["muted"]))
        output.append(c.rect(206, 157, 130, 30, accent, p["field"], 1.2))
        output.append(c.label("MERGED", 271, 179, 19, accent, anchor="middle", tracking=.8))
        output.append(f'<g transform="translate(604 32) scale(.94)">{DIAGRAMS[kind](c)}</g>')
    # Four small drafting ticks maintain the family across image boundaries.
    for x,y in [(14,14),(w-14,14),(14,h-14),(w-14,h-14)]:
        output.append(c.line(x-3,y,x+3,y,p["rule"],1))
        output.append(c.line(x,y-3,x,y+3,p["rule"],1))
    marker = f'<marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1 1L9 5L1 9" fill="none" stroke="{p["muted"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title description">
<title id="title">{html.escape(info["project"])} #{info["pr"]} — {html.escape(info["headline"])}</title>
<desc id="description">{html.escape(info["desc"])}</desc>
<defs>{marker}{"".join(c.definitions.values())}</defs>
{"".join(output)}
</svg>\n'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "assets" / "workshop")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for kind in CONTENT:
        for theme in PALETTES:
            for mobile in [False, True]:
                filename = f'proof-{kind}-{"mobile-" if mobile else ""}{theme}.svg'
                (args.output / filename).write_text(render(kind, theme, mobile), encoding="utf-8")
                print(filename)


if __name__ == "__main__":
    main()
