#!/usr/bin/env python3
"""Generate the original SSHNOX workshop SVG hero artwork.

Typography uses glyph outlines from locally installed URW Base35 fonts
(URW Bookman Demi/DemiItalic, Nimbus Sans, Nimbus Mono PS). The resulting
illustrations contain rendered letterforms, not font software or external
font requests. Original URW font license: AGPL with a font embedding
exception. No runtime dependency is needed by the committed SVG assets.

Run: python3 scripts/render_hero.py
"""
from pathlib import Path
import html
import math
import re
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'workshop'
FONTS = Path('/usr/share/fonts/opentype/urw-base35')
FONT_PATHS = {
    'display': FONTS / 'URWBookman-Demi.otf',
    'italic': FONTS / 'URWBookman-DemiItalic.otf',
    'mono': FONTS / 'NimbusMonoPS-Regular.otf',
    'sans': FONTS / 'NimbusSans-Regular.otf',
}

@lru_cache(None)
def font(name):
    return TTFont(FONT_PATHS[name])

GLYPH_DEFS = {}


def outline(text, x, y, size, fill, face='sans', tracking=0, anchor='start', opacity=1):
    """Render text with local reusable glyphs; retain the original advances."""
    f = font(face)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    scale = size / f['head'].unitsPerEm
    glyphs = [cmap.get(ord(c), '.notdef') for c in text]
    advance = sum(f['hmtx'][g][0] * scale for g in glyphs) + max(0, len(text)-1)*tracking
    if anchor == 'end': x -= advance
    elif anchor == 'middle': x -= advance/2
    uses = []
    offset = 0.0
    for character, glyph in zip(text, glyphs):
        key = f'g-{face}-{ord(character):x}'
        if character != ' ':
            if key not in GLYPH_DEFS:
                pen = SVGPathPen(gs)
                gs[glyph].draw(pen)
                d = re.sub(r'-?\d+\.\d+', lambda m: format(round(float(m[0]), 3), 'g'), pen.getCommands())
                GLYPH_DEFS[key] = f'<path id="{key}" d="{d}"/>'
            uses.append(f'<use href="#{key}" x="{offset:.6f}"/>')
        offset += f['hmtx'][glyph][0] + tracking/scale
    return (f'<g transform="translate({x:.6f} {y}) scale({scale:.9f} {-scale:.9f})" '
            f'fill="{fill}" opacity="{opacity}" aria-label="{html.escape(text, quote=True)}">'
            + ''.join(uses) + '</g>')

def line(x1,y1,x2,y2,color,width=1,extra=''):
    return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>'

def cross(x,y,color,opacity=.5):
    return f'<path d="M{x-5} {y}h10M{x} {y-5}v10" fill="none" stroke="{color}" opacity="{opacity}"/>'

PALETTES={
'light':dict(paper='#F4EBDD',ink='#26251F',muted='#746C5E',brass='#B48A4A',teal='#406D64',red='#A44F38',rule='#C9BCA6',face='#E5D9C4',side='#BEB39B',top='#EEE4D1',shadow='#C6B99F',screen='#203D35',phosphor='#D6E2BE',grid='#D7CBB7'),
'dark':dict(paper='#191D1B',ink='#EFE6D5',muted='#A9A394',brass='#CBA566',teal='#82B4A1',red='#CE8068',rule='#4C5147',face='#595C4F',side='#333B33',top='#6C7060',shadow='#101612',screen='#142D24',phosphor='#CEE3AE',grid='#30382F')}


def workstation(c):
    """Original axonometric technical illustration, local viewBox 0 0 550 370."""
    ink,muted,brass,teal=c['ink'],c['muted'],c['brass'],c['teal']
    parts=[]
    a=parts.append
    # Faint measured drawing field, axes and annotations.
    a('<g opacity=".52">')
    for yy in range(30,351,20):
        a(line(20,yy,530,yy,c['grid'],.65))
    for xx in range(30,531,20):
        a(line(xx,20,xx,350,c['grid'],.65))
    a('</g>')
    a('<g fill="none" stroke="'+c['rule']+'" stroke-width="1">')
    a('<path d="M41 311L291 359L513 232M90 58V322M363 40V305" stroke-dasharray="3 5"/>')
    a('<path d="M11 337L204 374M7 334l8 7M201 370l8 7M383 83L383 234M379 83h8M379 234h8"/>')
    a('</g>')
    # Ground hatching under the workbench.
    a('<path d="M34 318L210 352L395 251L219 217Z" fill="'+c['shadow']+'" opacity=".32"/>')
    a('<g fill="none" stroke="'+muted+'" stroke-width=".7" opacity=".27">')
    for i in range(17):
        x=47+i*8
        a(f'<path d="M{x} {325+(x-47)*.19}l154 -85"/>')
    a('</g>')
    # Monitor case, composed of three true axonometric planes.
    a('<path d="M90 85L160 45L345 80L275 120Z" fill="'+c['top']+'" stroke="'+ink+'" stroke-width="1.5"/>')
    a('<path d="M275 120L345 80L345 240L275 280Z" fill="'+c['side']+'" stroke="'+ink+'" stroke-width="1.5"/>')
    a('<path d="M90 85L275 120L275 280L90 245Z" fill="'+c['face']+'" stroke="'+ink+'" stroke-width="1.6"/>')
    a('<path d="M98 91L267 123L267 270L98 238Z" fill="none" stroke="'+c['top']+'" stroke-width="2"/>')
    a('<path d="M99 87L164 50L333 82" fill="none" stroke="'+brass+'" stroke-width="1.1"/>')
    # Engraved side vents follow the case plane.
    a('<g stroke="'+ink+'" stroke-width="2" opacity=".62">')
    for i in range(10):
        x=290+i*4.3
        a(line(x,134-(x-290)*.57,x,195-(x-290)*.57,ink,1.9))
    a('</g>')
    a('<path d="M293 219L327 200L327 217L293 236Z" fill="'+c['paper']+'" stroke="'+ink+'" stroke-width="1"/>')
    for x in [299,306,313,320]:
        a(line(x,219-(x-299)*.57,x,225-(x-299)*.57,muted,1))
    # Small rear connection and coiled cable.
    a('<path d="M345 211C377 193 397 203 393 230C390 249 372 242 385 229C398 216 425 228 419 245C414 262 395 249 412 238C427 228 450 240 442 255L464 269" fill="none" stroke="'+ink+'" stroke-width="4.5" stroke-linecap="round"/>')
    a('<path d="M345 211C377 193 397 203 393 230C390 249 372 242 385 229C398 216 425 228 419 245C414 262 395 249 412 238C427 228 450 240 442 255L464 269" fill="none" stroke="'+c['top']+'" stroke-width="1.3" stroke-linecap="round"/>')
    a('<path d="M459 265l12 -7 15 9 -12 7Z" fill="'+c['side']+'" stroke="'+ink+'"/>')
    a('<path d="M474 273v7l12 -7v-6" fill="'+c['face']+'" stroke="'+ink+'"/>')
    # Front screen is drawn in its own sheared plane.
    a('<g transform="matrix(1 .189 0 1 90 85)">')
    a('<rect x="14" y="17" width="157" height="112" rx="11" fill="'+ink+'"/>')
    a('<rect x="22" y="24" width="141" height="96" rx="6" fill="url(#screen)" stroke="'+brass+'" stroke-width="1"/>')
    a('<g clip-path="url(#screenclip)" opacity=".19" stroke="'+c['phosphor']+'" stroke-width=".4">')
    for y in range(29,120,4): a(line(23,y,162,y,c['phosphor'],.4))
    a('</g>')
    # Two routed S marks form the screen's identity: no fabricated code or metrics.
    a('<g fill="none" stroke="'+c['phosphor']+'" stroke-width="2.3" stroke-linecap="square" stroke-linejoin="round">')
    a('<path d="M85 48H65L58 55V60L65 67H78L85 74V84L78 91H58"/>')
    a('<path d="M125 48H105L98 55V60L105 67H118L125 74V84L118 91H98"/>')
    a('</g>')
    a('<g fill="'+c['phosphor']+'">')
    for x,y in [(58,48),(85,67),(58,91),(98,48),(125,67),(98,91)]: a(f'<rect x="{x-2}" y="{y-2}" width="4" height="4"/>')
    a('</g>')
    a('<path class="trace" pathLength="100" d="M33 103H48V76H58M125 76H146V38H151" fill="none" stroke="'+c['phosphor']+'" stroke-width="1.3"/>')
    a('<path d="M32 36h16M32 40h8M135 103h16M143 107h8" stroke="'+c['phosphor']+'" opacity=".5"/>')
    a(outline('SSHNOX',26,146,8.5,ink,'mono',1.1))
    a('<circle class="lamp" cx="159" cy="142" r="2.5" fill="'+teal+'"/>')
    a('<path d="M159 134v3M159 147v3M151 142h3M164 142h3" stroke="'+teal+'" stroke-width=".7"/>')
    a('</g>')
    # Two mechanical buttons on the side.
    a('<path d="M325 225l7 -4v7l-7 4Z" fill="'+brass+'" stroke="'+ink+'" stroke-width=".8"/>')
    # Keyboard, whose keys occupy a single axonometric plane.
    a('<path d="M92 278L278 314L218 351L32 315Z" fill="'+c['top']+'" stroke="'+ink+'" stroke-width="1.5"/>')
    a('<path d="M32 315L218 351V360L32 324Z" fill="'+c['face']+'" stroke="'+ink+'" stroke-width="1.2"/>')
    a('<path d="M218 351L278 314V323L218 360Z" fill="'+c['side']+'" stroke="'+ink+'" stroke-width="1.2"/>')
    a('<g transform="matrix(1 .193 -1.3 .8 92 278)" stroke="'+ink+'" stroke-width=".8">')
    for row in range(4):
        for col in range(13):
            if row==3 and 3<=col<=9: continue
            x=11+col*12.5+(2 if row==1 else 0)
            y=6+row*8
            fill=brass if (row,col)==(0,0) else c['face']
            a(f'<rect x="{x}" y="{y}" width="9.5" height="5.8" rx=".5" fill="{fill}"/>')
    a('<rect x="48" y="30" width="84.5" height="5.8" rx=".5" fill="'+c['face']+'"/>')
    a('</g>')
    # A separate stack of local working notes.
    a('<path d="M403 91L463 103L503 81L443 69Z" fill="'+c['side']+'" stroke="'+ink+'"/>')
    a('<path d="M403 85L463 97L503 75L443 63Z" fill="'+c['face']+'" stroke="'+ink+'"/>')
    a('<path d="M403 78L463 90L503 68L443 56Z" fill="'+c['top']+'" stroke="'+ink+'" stroke-width="1.2"/>')
    a('<g stroke="'+teal+'" stroke-width="1.2" fill="none">')
    a('<path d="M420 76l12 -6 29 6 -12 6Z"/><path d="M438 67l8 -4 28 6 -8 4Z"/>')
    a('</g>')
    # A visible data path from the notes to the workstation, with brass emphasis.
    a('<path d="M462 99V132L392 171H347" fill="none" stroke="'+c['rule']+'" stroke-width="1.8"/>')
    a('<path class="trace route2" pathLength="100" d="M462 99V132L392 171H347" fill="none" stroke="'+brass+'" stroke-width="1.8"/>')
    a('<circle cx="462" cy="99" r="3" fill="'+c['paper']+'" stroke="'+brass+'"/>')
    a('<circle cx="347" cy="171" r="3" fill="'+brass+'"/>')
    # Diagram annotations with proper visual anchor lines.
    a('<path d="M172 45L172 18H96M306 265L342 284H399M454 57V28H503" fill="none" stroke="'+muted+'" stroke-width=".8"/>')
    a(outline('LOCAL MACHINE',16,21,10,muted,'mono',.6))
    a(outline('WORKING NOTES',429,20,10,muted,'mono',.3))
    a(outline('A PLACE TO BUILD.',402,288,10,muted,'mono',.2))
    a(outline('IDEAS IN / TOOLS OUT',396,337,9.8,muted,'mono',.1,anchor='middle'))
    a('<path d="M300 334h18M473 334h18" stroke="'+muted+'" stroke-width=".8"/>')
    a(cross(32,77,brass))
    a(cross(517,174,brass))
    a('<path d="M33 110v55m-3 -55h6m-6 55h6" stroke="'+c['rule']+'"/>')
    a(outline('01',30,101,9,muted,'mono'))
    a('<path d="M512 308v23h-23" fill="none" stroke="'+brass+'" stroke-width="1"/>')
    return ''.join(parts)


def make(theme, mobile=False, static=False):
    GLYPH_DEFS.clear()
    c=PALETTES[theme]
    w,h=(600,550) if mobile else (1200,440)
    parts=[]
    a=parts.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">')
    a('<title id="title">Shoaib Shah — Local-first software and developer tools</title>')
    a('<desc id="desc">SSHNOX Software Workshop. A vintage technical illustration of a local workstation, working notes and a routed data path. Open-source contributor in Lahore, Pakistan. The name and role are visible throughout a short optional animation.</desc>')
    a('<defs><!--GLYPH-DEFS--><linearGradient id="screen" x1="0" y1="0" x2="1" y2="1"><stop stop-color="'+c['screen']+'"/><stop offset="1" stop-color="#11251E"/></linearGradient><clipPath id="screenclip"><rect x="22" y="24" width="141" height="96" rx="6"/></clipPath></defs>')
    if not static: a('<style>@media(prefers-reduced-motion:no-preference){.trace{stroke-dasharray:100;animation:route 4.6s cubic-bezier(.2,.6,.3,1) both}.route2{animation-delay:.25s;animation-duration:4.2s}.lamp{animation:signal 4.6s ease-out both}}@keyframes route{0%{stroke-dashoffset:100;opacity:.25}20%{opacity:1}100%{stroke-dashoffset:0;opacity:1}}@keyframes signal{0%,22%{opacity:.35}35%{opacity:1}48%{opacity:.5}64%,100%{opacity:1}}</style>')
    a(f'<path d="M0 0H{w}V{h}H0Z" fill="{c["paper"]}"/>')
    # Narrow asymmetric printed border and book-spine rule.
    a(f'<path d="M14 14H{w-14}V{h-14}H14Z" fill="none" stroke="{c["rule"]}" stroke-width="1"/>')
    a(f'<path d="M20 14V{h-14}" stroke="{c["brass"]}" stroke-width="2"/>')
    if mobile:
        a(outline('SSHNOX',32,38,12,c['ink'],'mono',2))
        a(outline('SOFTWARE WORKSHOP',568,38,11,c['muted'],'mono',1,anchor='end'))
        a(line(32,53,568,53,c['rule']))
        a(outline('Shoaib Shah.',31,128,66,c['ink'],'display',-.8))
        a(outline('Local-first software',33,167,23,c['ink'],'sans'))
        a(outline('& developer tools',33,196,23,c['ink'],'sans'))
        a('<g transform="translate(75 208) scale(.80)">'+workstation(c)+'</g>')
        a(line(32,508,568,508,c['rule']))
        a(outline('OPEN SOURCE',32,531,10.8,c['muted'],'mono',.7))
        a(outline('LAHORE, PK',568,531,10.8,c['muted'],'mono',.7,anchor='end'))
    else:
        # Masthead with original circuit-like SS monogram.
        a('<g fill="none" stroke="'+c['ink']+'" stroke-width="1.7"><path d="M55 29H47L43 33v2l4 3h4l4 3v1l-4 3h-8M73 29H65L61 33v2l4 3h4l4 3v1l-4 3h-8"/></g>')
        a(outline('SSHNOX',88,40,12,c['ink'],'mono',2.3))
        a(outline('SOFTWARE WORKSHOP',292,40,12,c['muted'],'mono',1.1))
        a(outline('BUILD / REPAIR / EXPLORE',1157,40,11.3,c['muted'],'mono',.8,anchor='end'))
        a(line(43,60,1157,60,c['rule']))
        a(outline('Shoaib',42,176,116,c['ink'],'display',-1.2))
        a(outline('Shah.',40,282,121,c['ink'],'italic',-.6))
        a(outline('Local-first software',47,328,25,c['ink'],'sans'))
        a(outline('& developer tools',47,359,25,c['ink'],'sans'))
        # A short index rule anchors typography without a boxed label.
        a(line(472,322,534,322,c['brass'],1.4))
        a(outline('CODE',472,342,10,c['muted'],'mono',1.2))
        a(outline('WITH CARE.',472,358,10,c['muted'],'mono',.5))
        a('<g transform="translate(603 70) scale(.91)">'+workstation(c)+'</g>')
        a(line(43,395,1157,395,c['rule']))
        a(outline('OPEN-SOURCE CONTRIBUTOR',43,419,11.3,c['muted'],'mono',1))
        a(outline('LAHORE, PAKISTAN',1157,419,11.3,c['muted'],'mono',1,anchor='end'))
        a('<path d="M552 412h48M576 408v8" stroke="'+c['brass']+'" stroke-width="1"/>')
    a('</svg>')
    return ''.join(parts).replace('<!--GLYPH-DEFS-->', ''.join(GLYPH_DEFS.values()))


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    for theme in ('light','dark'):
        for mobile in (False,True):
            name=f'hero-{"mobile-" if mobile else ""}{theme}.svg'
            path=OUT/name
            path.write_text(make(theme,mobile))
            print(f'{path.relative_to(ROOT)} {path.stat().st_size} bytes')
            static_path=OUT/f'hero-{"mobile-" if mobile else ""}static-{theme}.svg'
            static_path.write_text(make(theme,mobile,static=True))
            print(f'{static_path.relative_to(ROOT)} {static_path.stat().st_size} bytes')

if __name__=='__main__':
    main()
