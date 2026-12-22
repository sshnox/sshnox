#!/usr/bin/env python3
"""Render the SSHNOX workshop chapter marks, project schematic, tools and footer.

All visible lettering is converted to outlines, so the SVGs have no runtime
font dependency. Build dependencies: Python 3 + fontTools. Display: URW Bookman
Demi; labels: Nimbus Mono PS Regular. Fonts come from Debian fonts-urw-base35:
https://github.com/ArtifexSoftware/urw-base35-fonts (2015 URW Software;
2013–2014 (URW)++ Design & Development; AGPL-3 with Font exception).
The font files themselves are not bundled by this generator.

Run from any directory: python3 scripts/render_project_art.py
The artwork and icons are original SVG geometry. The mdlive drawing is an
illustrative schematic, not a screenshot of an implemented editor or server.
"""
from pathlib import Path
from html import escape
from functools import lru_cache
import math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'workshop'
OUT.mkdir(parents=True, exist_ok=True)
FONT_DIR = Path('/usr/share/fonts/opentype/urw-base35')
FONTS = {
    'display': TTFont(FONT_DIR / 'URWBookman-Demi.otf'),
    'mono': TTFont(FONT_DIR / 'NimbusMonoPS-Regular.otf'),
}
PALETTES = {
    'light': dict(bg='#F4EBDD', ink='#26251F', muted='#746C5E', brass='#B48A4A', teal='#406D64', red='#A44F38', rule='#CABDA5', inset='#EBE0CD'),
    'dark': dict(bg='#191D1B', ink='#EFE6D5', muted='#A9A394', brass='#CBA566', teal='#8DB4A7', red='#D7886F', rule='#49514A', inset='#232A25'),
}

def n(v):
    return f'{v:.3f}'.rstrip('0').rstrip('.')

@lru_cache(maxsize=None)
def glyph_info(font_name, character):
    font = FONTS[font_name]
    cmap = font.getBestCmap()
    glyph_name = cmap.get(ord(character), '.notdef')
    gs = font.getGlyphSet()
    pen = SVGPathPen(gs)
    gs[glyph_name].draw(pen)
    return pen.getCommands(), font['hmtx'][glyph_name][0], font['head'].unitsPerEm

class SVG:
    def __init__(self, width, height, theme, title, desc):
        self.width, self.height, self.theme = width, height, theme
        self.p = PALETTES[theme]
        self.title, self.desc = title, desc
        self.body = []
        self.glyphs = {}
        self.extra_defs = []
        self.css = ''
        self.add(f'<rect width="{width}" height="{height}" fill="{self.p["bg"]}"/>')

    def add(self, source):
        self.body.append(source)

    def line(self, x1, y1, x2, y2, color='rule', width=1, **attrs):
        attr = ' '.join(f'{k.replace("_", "-")}="{escape(str(v), quote=True)}"' for k, v in attrs.items())
        self.add(f'<path d="M{n(x1)} {n(y1)}H{n(x2)}" fill="none" stroke="{self.p[color]}" stroke-width="{width}" {attr}/>' if y1 == y2 else f'<path d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}" fill="none" stroke="{self.p[color]}" stroke-width="{width}" {attr}/>')

    def rect(self, x, y, w, h, fill='inset', stroke=None, width=1):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{self.p[fill] if fill else "none"}"'+ (f' stroke="{self.p[stroke]}" stroke-width="{width}"' if stroke else '') + '/>')

    def circle(self, x, y, r, fill=None, stroke='rule', width=1):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{self.p[fill] if fill else "none"}" stroke="{self.p[stroke]}" stroke-width="{width}"/>')

    def text_width(self, text, size, font='display', spacing=0):
        return sum(glyph_info(font, c)[1] / glyph_info(font, c)[2] * size + spacing for c in text) - (spacing if text else 0)

    def text(self, text, x, y, size, color='ink', font='display', spacing=0, anchor='start'):
        if anchor == 'end': x -= self.text_width(text, size, font, spacing)
        elif anchor == 'middle': x -= self.text_width(text, size, font, spacing)/2
        uses = []
        cursor = 0
        for c in text:
            data, advance, upm = glyph_info(font, c)
            key = f'g-{font}-{ord(c):x}'
            if data:
                self.glyphs[key] = data
                uses.append(f'<use href="#{key}" transform="translate({n(cursor)} 0) scale({n(size/upm)} {-size/upm})"/>')
            cursor += advance/upm*size + spacing
        self.add(f'<g aria-label="{escape(text, quote=True)}" fill="{self.p[color]}" transform="translate({n(x)} {n(y)})">'+''.join(uses)+'</g>')

    def path(self, d, color='ink', width=1.6, fill=None, extra=''):
        self.add(f'<path d="{d}" fill="{self.p[fill] if fill else "none"}" stroke="{self.p[color]}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')

    def save(self, filename):
        defs = ''.join(f'<path id="{key}" d="{value}"/>' for key,value in sorted(self.glyphs.items())) + ''.join(self.extra_defs)
        output = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(self.title)}</title><desc id="desc">{escape(self.desc)}</desc>
<metadata>Original SSHNOX workshop artwork. Lettering outlines: URW Bookman Demi and Nimbus Mono PS from ArtifexSoftware/urw-base35-fonts. No external resources or scripts.</metadata>
<defs>{defs}</defs>
<style>{self.css}</style>
{''.join(self.body)}
</svg>'''
        p = OUT / filename
        p.write_text(output)
        return p


def cross(s,x,y,r=5,color='brass'):
    s.line(x-r,y,x+r,y,color)
    s.line(x,y-r,x,y+r,color)


def section(slug, index, title, caption, theme, mobile):
    w,h = (600,94) if mobile else (1200,90)
    s = SVG(w,h,theme,title,f'Chapter {index}: {title}.')
    s.line(24,13,w-24,13,'ink',1.5)
    s.rect(24,29,43,42,'ink')
    s.text(index,45.5,57,23,'bg','mono',anchor='middle')
    title_size = 31.5 if mobile and len(title)>20 else 34 if mobile else 43
    s.text(title,86,62,title_size)
    if not mobile:
        s.text(caption,w-30,59,15.5,'muted','mono',anchor='end',spacing=.9)
    s.line(24,h-7,w-24,h-7,'rule')
    return s.save(f'section-{slug}{"-mobile" if mobile else ""}-{theme}.svg')


def document(s,x,y,w,h,label,mark,accent='teal',mobile=False):
    s.rect(x+5,y+5,w,h,'inset')
    s.rect(x,y,w,h,'bg','rule',1.4)
    s.line(x,y,x+w,y,accent,3)
    size=21 if mobile else 18
    s.text(label,x+18,y+27,size,'muted','mono')
    s.text(mark,x+18,y+h-22,29 if mobile else 31,accent)
    yy=y+h-34
    s.line(x+w-74,yy,x+w-22,yy,'muted',1.4)
    s.line(x+w-74,yy+10,x+w-37,yy+10,'rule',1.4)


def mdlive(theme,mobile,static=False):
    w,h = (600,512) if mobile else (1200,398)
    s=SVG(w,h,theme,'mdlive — concurrent edits, shared state','Illustrative concurrency schematic. Two independent edit histories converge to a shared document. The CRDT library is implemented; the editor and server are planned.')
    s.rect(12,12,w-24,h-24,None,'rule')
    cross(s,24,24)
    cross(s,w-24,h-24)
    if mobile:
        s.text('MDLIVE / CRDT LIBRARY',28,47,20,'muted','mono',spacing=.4)
        s.text('mdlive',28,104,62)
        s.rect(354,64,216,35,'teal')
        s.text('IN PROGRESS',462,87,21,'bg','mono',anchor='middle')
        s.text('Concurrent edits. Shared state.',28,144,25)
        document(s,28,179,252,102,'LOCAL A','edit A','teal',True)
        document(s,320,179,252,102,'LOCAL B','edit B','brass',True)
        d1='M154 282V299Q154 313 173 313H277Q300 313 300 335'
        d2='M446 282V299Q446 313 427 313H323Q300 313 300 335'
        s.path(d1,'rule',2)
        s.path(d2,'rule',2)
        s.path(d1,'teal',2.7,extra='class="trace trace-a"')
        s.path(d2,'brass',2.7,extra='class="trace trace-b"')
        s.circle(300,313,8,'bg','ink',1.8)
        s.path('M294 328L300 335L306 328','ink',1.8)
        document(s,150,341,300,91,'SHARED STATE','A + B','teal',True)
        s.text('LIBRARY IMPLEMENTED',28,468,20,'teal','mono')
        s.text('Editor + server: planned',28,493,18.5,'muted','mono')
        s.text('SCHEMATIC',568,493,16,'muted','mono',anchor='end')
    else:
        s.text('MDLIVE / CRDT LIBRARY',40,43,19,'muted','mono',spacing=.8)
        s.text('mdlive',40,109,70)
        s.text('Concurrent edits. Shared state.',330,102,34)
        s.rect(962,67,196,34,'teal')
        s.text('IN PROGRESS',1060,90,20,'bg','mono',anchor='middle')
        document(s,45,148,286,76,'LOCAL A','edit A','teal')
        document(s,45,250,286,76,'LOCAL B','edit B','brass')
        # These connectors are the motion layer; the full explanatory state is always visible.
        d1='M336 186H430Q480 186 510 210L550 238H802'
        d2='M336 288H430Q480 288 510 266L550 238H802'
        s.path(d1,'rule',2)
        s.path(d2,'rule',2)
        s.path(d1,'teal',3,extra='class="trace trace-a"')
        s.path(d2,'brass',3,extra='class="trace trace-b"')
        s.circle(550,238,9,'bg','ink',1.8)
        s.path('M791 232L802 238L791 244','ink',2)
        s.text('MERGE',664,214,20,'ink','mono',spacing=2,anchor='middle')
        s.text('independent operations',655,273,16.5,'muted','mono',anchor='middle')
        document(s,815,171,340,134,'SHARED STATE','A + B','teal')
        s.line(40,347,1160,347,'rule')
        s.text('LIBRARY IMPLEMENTED',40,375,19,'teal','mono',spacing=.7)
        s.text('Editor + server: planned',465,375,19,'muted','mono')
        s.text('ILLUSTRATIVE SCHEMATIC',1160,375,16,'muted','mono',anchor='end')
    s.css='''
.trace{stroke-dasharray:none;stroke-dashoffset:0}
@media (prefers-reduced-motion: no-preference){
 .trace{stroke-dasharray:680;animation:trace 4.2s cubic-bezier(.2,.6,.3,1) 1 both}
 .trace-b{animation-delay:0s}
}
@keyframes trace{0%,12%{stroke-dashoffset:680}82%,100%{stroke-dashoffset:0}}
@media (prefers-reduced-motion: reduce){.trace{animation:none;stroke-dasharray:none;stroke-dashoffset:0}}
'''
    if static:
        s.css='.trace{stroke-dasharray:none;stroke-dashoffset:0}'
    return s.save(f'mdlive{"-mobile" if mobile else ""}{"-static" if static else ""}-{theme}.svg')


def toolkit_icon(s,tool,cx,cy,scale=1):
    p=s.p
    s.add(f'<g transform="translate({cx} {cy}) scale({scale})">')
    if tool in ('TypeScript','JavaScript'):
        s.rect(-28,-28,56,56,None,'teal' if tool=='TypeScript' else 'brass',2.1)
        s.path('M-28 -12H28M-12 -28V-12','rule',1)
        s.text('TS' if tool=='TypeScript' else 'JS',0,17,30,'teal' if tool=='TypeScript' else 'brass','mono',anchor='middle')
    elif tool=='Python':
        s.path('M-4 -27H15Q27 -27 27 -15V-2H1Q-12 -2 -12 11V22H-21Q-31 22 -31 10V-2Q-31 -13 -19 -13H4V-18H-14V-17Q-14 -27 -4 -27Z','teal',2)
        s.path('M4 27H-15Q-27 27 -27 15V2H-1Q12 2 12 -11V-22H21Q31 -22 31 -10V2Q31 13 19 13H-4V18H14V17Q14 27 4 27Z','brass',2)
        s.circle(-5,-20,2,'teal','teal')
        s.circle(5,20,2,'brass','brass')
    elif tool=='Go':
        s.line(-36,-17,-17,-17,'teal',2)
        s.line(-39,-7,-20,-7,'teal',2)
        s.line(-34,3,-20,3,'teal',2)
        s.text('GO',5,15,40,'teal','mono',anchor='middle')
    elif tool=='Rust':
        for a in range(0,360,30):
            s.add(f'<path d="M-4 -31H4L5 -25H-5Z" fill="{p["brass"]}" transform="rotate({a})"/>')
        s.circle(0,0,26,None,'brass',2)
        s.circle(0,0,21,None,'rule',1)
        s.text('R',0,13,37,'ink','display',anchor='middle')
    else:
        s.path('M0 -33L33 0L0 33L-33 0Z','red',2)
        s.path('M-11 -12L11 10M-11 -12V11','red',2.5)
        for x,y in [(-11,-12),(11,10),(-11,11)]:s.circle(x,y,3.7,'bg','red',2.2)
    s.add('</g>')


def toolkit(theme,mobile):
    w,h=(600,346) if mobile else (1200,168)
    s=SVG(w,h,theme,'Working toolkit','TypeScript, JavaScript, Python, Go, Rust and Git. Tools used in the projects and contributions; no proficiency rating is implied.')
    s.line(22,10,w-22,10,'rule')
    s.line(22,h-10,w-22,h-10,'rule')
    tools=['TypeScript','JavaScript','Python','Go','Rust','Git']
    cellw=200
    for i,tool in enumerate(tools):
        col=i%3 if mobile else i
        row=i//3 if mobile else 0
        cx=col*cellw+100
        cy=row*163+62 if mobile else 59
        if col>0:s.line(col*cellw,25+row*163,col*cellw,143+row*163,'rule')
        toolkit_icon(s,tool,cx,cy,1)
        s.text(tool,cx,cy+68,26 if len(tool)>8 else 28,'ink','display',anchor='middle')
        s.text(f'{i+1:02d}',cx,cy+92,15,'muted','mono',anchor='middle')
    return s.save(f'toolkit{"-mobile" if mobile else ""}-{theme}.svg')


def footer(theme,mobile):
    w,h=(600,206) if mobile else (1200,148)
    s=SVG(w,h,theme,'SSHNOX — built in public','Local tools, careful fixes and useful experiments. Shoaib Shah’s software workshop.')
    s.line(24,18,w-24,18,'ink',1.7)
    s.line(24,23,w-24,23,'rule')
    if mobile:
        s.text('SSHNOX',24,90,60)
        s.text('BUILT IN PUBLIC',25,134,23,'teal','mono',spacing=1.2)
        s.text('TOOLS / FIXES / EXPERIMENTS',25,176,19,'muted','mono',spacing=.6)
        x,y=529,91
    else:
        s.text('SSHNOX',28,98,65)
        s.line(372,49,372,112,'rule')
        s.text('BUILT IN PUBLIC',410,68,23,'teal','mono',spacing=1.7)
        s.text('Local tools. Careful fixes. Useful experiments.',410,103,23)
        x,y=1124,76
    s.circle(x,y,30,None,'brass',1.4)
    s.circle(x,y,23,None,'rule',1)
    # Same paired circuit-S monogram used by the hero, scaled into the colophon.
    s.add(f'<g transform="translate({x-19.5} {y-10.4}) scale(1.3) translate(-43 -29)"><path d="M55 29H47L43 33v2l4 3h4l4 3v1l-4 3h-8M73 29H65L61 33v2l4 3h4l4 3v1l-4 3h-8" fill="none" stroke="{s.p["ink"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.line(24,h-14,w-24,h-14,'rule')
    return s.save(f'footer{"-mobile" if mobile else ""}-{theme}.svg')


def main():
    files=[]
    for theme in PALETTES:
        for mobile in (False,True):
            for slug,index,title,caption in [
                ('contributions','01','Selected contributions','ACCEPTED UPSTREAM'),
                ('projects','02','Selected projects','SOFTWARE YOU CAN EXPLORE'),
                ('workbench','03','On the workbench','CURRENT EXPLORATION'),
                ('tools','04','Tools & working notes','A PRACTICAL TOOLKIT'),
            ]:
                files.append(section(slug,index,title,caption,theme,mobile))
            files += [mdlive(theme,mobile),mdlive(theme,mobile,static=True),toolkit(theme,mobile),footer(theme,mobile)]
    print('\n'.join(str(p.relative_to(ROOT)) for p in files))
    print(f'{len(files)} SVGs; {sum(p.stat().st_size for p in files):,} bytes total')

if __name__=='__main__':main()
