#!/usr/bin/env python3
"""Render the workshop's project title plate, local-tool schematic and links.

The Transformer graphic is an explanatory pipeline, not a screenshot.
The actual demo screenshot is kept separately and unedited.
"""
from pathlib import Path
import re
from render_project_art import SVG

OUT = Path(__file__).resolve().parents[1] / "assets" / "workshop"

def finalize(s, stem, theme, mobile=False, animated=False):
    suffix = "-mobile" if mobile else ""
    path=s.save(f"{stem}{suffix}-{theme}.svg")
    if animated:
        source=path.read_text()
        static=re.sub(r"<style>.*?</style>", "<style/>", source, flags=re.S)
        (OUT/f"{stem}{suffix}-static-{theme}.svg").write_text(static)

def transformer(theme,mobile):
    w,h=(600,238) if mobile else (1200,176)
    s=SVG(w,h,theme,"Transformer Lab — interactive teaching demo",
          "Six illustrative stages: tokenize, embed, position, attention, feed-forward and output. See the adjacent real screenshot and live demo.")
    s.line(24,15,w-24,15,"brass",1.4)
    s.text("PROJECT 01 / INTERACTIVE EXPLORATION",26,43,17 if mobile else 16,"muted","mono",spacing=.8)
    s.text("Transformer Lab",24,100 if mobile else 108,44 if mobile else 60)
    s.text("A small lab for a big idea.",26,133 if mobile else 147,22 if mobile else 21,"muted","mono")
    x0=42 if mobile else 713
    y=181 if mobile else 93
    step=101 if mobile else 82
    names=["TOKEN","EMBED","POS","ATTN","FFN","OUT"]
    s.line(x0,y,x0+5*step,y,"rule",2)
    s.css="""@media (prefers-reduced-motion: no-preference){.flow{stroke-dasharray:12 600;animation:pass 3.6s ease-in-out 1 both}}@keyframes pass{0%{stroke-dashoffset:0;opacity:0}12%{opacity:1}85%{opacity:1}100%{stroke-dashoffset:-600;opacity:0}}"""
    s.path(f"M{x0} {y}H{x0+5*step}","brass",3,extra='class="flow"')
    for i,label in enumerate(names):
        x=x0+i*step
        s.rect(x-23,y-22,46,44,"inset","teal" if i==3 else "rule",1.3)
        s.text(str(i+1).zfill(2),x,y+7,20,"teal" if i==3 else "ink","mono",anchor="middle")
        s.text(label,x,y+43,18 if mobile else 16,"muted","mono",anchor="middle")
    s.line(24,h-8,w-24,h-8,"rule")
    finalize(s,"feature-transformer",theme,mobile,True)

def image_file(s,x,y,scale=1,with_metadata=False):
    p=s.p
    s.add(f'<g transform="translate({x} {y}) scale({scale})">')
    s.path("M0 0H80L104 24V128H0Z","ink",1.5,fill="inset")
    s.path("M80 0V24H104","ink",1.5)
    s.rect(16,36,72,55,None,"teal",1.2)
    s.circle(70,49,5,"brass","brass")
    s.path("M18 86L39 61L56 77L67 65L86 86","teal",1.2)
    s.line(17,105,86,105,"rule",1)
    s.line(17,113,64,113,"rule",1)
    if with_metadata:
        s.rect(60,97,61,21,"bg","red",1)
        s.text("EXIF",90,113,18,"red","mono",anchor="middle")
        s.rect(60,123,61,21,"bg","brass",1)
        s.text("XMP",90,139,18,"brass","mono",anchor="middle")
    s.add("</g>")

def excise(theme,mobile):
    w,h=(600,382) if mobile else (1200,260)
    s=SVG(w,h,theme,"excise — local image metadata tool",
          "Illustrative workflow: inspect image metadata, choose what to remove, save a local copy. This is a schematic, not a screenshot.")
    s.rect(12,12,w-24,h-24,None,"rule")
    s.line(24,31,55,31,"teal",3)
    s.text("PROJECT 02 / LOCAL BROWSER TOOL",68,37,17 if mobile else 16,"muted","mono",spacing=.6)
    s.text("excise",28,110 if mobile else 128,64 if mobile else 78)
    s.text("Image metadata, locally.",29,145 if mobile else 172,21 if mobile else 23,"ink","mono")
    if not mobile:
        s.text("One HTML file. No build step.",29,208,16,"muted","mono")
    x1,x2,y,scale=(49,436,202,.9) if mobile else (668,1030,79,1.05)
    image_file(s,x1,y,scale,True)
    image_file(s,x2,y,scale,False)
    ay=y+59
    left=x1+135*scale
    right=x2-24
    s.path(f"M{left} {ay}H{right}m-8 -5 8 5 -8 5","brass",1.8)
    mx=(left+right)/2
    s.text("INSPECT",mx,ay-34,20 if mobile else 17,"muted","mono",anchor="middle")
    s.text("CHOOSE",mx,ay-12,20 if mobile else 17,"ink","mono",anchor="middle")
    s.text("SAVE",mx,ay+36,20 if mobile else 17,"muted","mono",anchor="middle")
    s.text("SCHEMATIC",w-29,h-24,16 if mobile else 14,"muted","mono",anchor="end",spacing=.6)
    s.text("SOURCE + LOCAL RUN INSTRUCTIONS",28,h-24,16,"teal","mono",spacing=.2)
    finalize(s,"feature-excise",theme,mobile)

def action(label,slug,theme,icon):
    s=SVG(240,62,theme,label,label)
    s.rect(1,1,238,60,None,"rule")
    if icon=="play":
        s.path("M20 19L37 31L20 43Z","teal",1.5,fill="teal")
    elif icon=="repo":
        s.path("M18 18H37V44H18ZM22 18V44M27 25h5M27 31h5","teal",1.5)
    else:
        s.path("M17 23H38V39H17ZM17 23L28 32L38 23","teal",1.5)
    s.text(label,51,38,20,"ink","mono")
    s.path("M207 31h15m-6 -6 6 6 -6 6","brass",1.4)
    finalize(s,"link-"+slug,theme)

def main():
    for theme in ["light","dark"]:
        for mobile in [False,True]:
            transformer(theme,mobile)
            excise(theme,mobile)
        for label,slug,icon in [("Open the lab","demo","play"),("Repositories","repos","repo"),("Connect","contact","mail")]:
            action(label,slug,theme,icon)

if __name__=="__main__":
    main()

