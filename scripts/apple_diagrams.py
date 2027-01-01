#!/usr/bin/env python3
"""One visual system for editorial charts and diagrams; never recolor photos or logos.

The transformation alters only presentation colors and typography, not geometry,
text, data, arrows, links or picture assets. Run with --write for source SVGs;
the Pages builder runs the same transformation on every eligible published SVG.
"""
from __future__ import annotations
import argparse
import colorsys
import re
from pathlib import Path
from xml.etree import ElementTree as ET

VERSION = "apple-editorial-v47"
ROOT = Path(__file__).resolve().parents[1]
FONT = '-apple-system, BlinkMacSystemFont, Helvetica Neue, PingFang SC, Noto Sans CJK SC, Microsoft YaHei, Arial, sans-serif'
PAPER = '#f5f5f7'
INK = '#1d1d1f'
MUTED = '#6e6e73'
LINE = '#d2d2d7'
BLUE = '#0066cc'
# Explicit multi-series palette, shared with the web ranking bars.
SWATCHES = {
    '#205d9c': '#0066cc', '#259d9a': '#087f83', '#d29334': '#a86100',
    '#8763b8': '#7453b7', '#45833f': '#287946', '#cd726e': '#bd4349',
    '#1d5a78': '#0066cc', '#1e5577': '#0066cc', '#007d79': '#087f83', '#e7f2f6': '#eaf3ff', '#b6c7c9': '#d2d2d7', '#d77c3f': '#0066cc',
}
# Preserve exact colors when already in the new system, and the six legend keys.
KEEP = {PAPER, INK, MUTED, LINE, BLUE, '#ffffff', '#000000',
        '#0071e3', '#e8e8ed', '#86868b', '#515154', '#d8e8fa',
        '#eaf3ff', '#eaf5ef', '#fceee9', '#f2eefb', '#f9f3e7',
        *SWATCHES.values()}
HEX = re.compile(r'^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$')
ATTR = re.compile(r'(?P<name>\b(?:fill|stroke|stop-color|flood-color|color))\s*=\s*(?P<q>["\'])(?P<val>[^"\']+)(?P=q)')
STYLE = re.compile(r'(?P<name>(?<![\w-])(?:fill|stroke|stop-color|flood-color|color))(?P<sep>\s*:\s*)(?P<val>#[0-9a-fA-F]{3,8}\b|[A-Za-z]+)(?![\w-])')
FONTS = re.compile(r'\bfont-family\s*=\s*(?P<q>["\']).*?(?P=q)')
TAG = re.compile(r'<(?P<tag>[\w:-]+)\b(?P<attrs>(?:[^>"\']|"[^"]*"|\'[^\']*\')*)>', re.S)
NAMES = {'white':'#ffffff','black':'#000000','gray':'#808080','grey':'#808080','silver':'#c0c0c0'}

def eligible(path: str | Path) -> bool:
    p = Path(path)
    if p.suffix.lower() != '.svg':
        return False
    s = p.as_posix()
    return s.startswith(('visuals/', 'product-visuals/', 'atlas/', 'comparisons/figures/',
                         'frameworks/figures/', 'history/civilization/')) or s in {'images/industrial-timeline.svg','images/amd.svg','images/anthropic.svg','images/deepmind.svg','images/nvidia.svg','images/openai.svg'}

def rgb(hexval):
    x = hexval.lstrip('#')
    if len(x)==3: x=''.join(c*2 for c in x)
    return tuple(int(x[i:i+2],16)/255 for i in (0,2,4))

def hexrgb(vals):
    return '#'+''.join(f'{min(255,max(0,round(v*255))):02x}' for v in vals)

def palette(value: str, role: str = 'fill', *, text: bool = False, background: bool = False) -> str:
    v = NAMES.get(value.lower(),value.lower())
    if not HEX.fullmatch(v): return value
    v=hexrgb(rgb(v))
    if background and v != '#ffffff' and colorsys.rgb_to_hls(*rgb(v))[1] > .78: return PAPER
    if v in KEEP:return v
    if v in SWATCHES:return SWATCHES[v]
    r,g,b=rgb(v)
    hue,light,sat=colorsys.rgb_to_hls(r,g,b)
    if light>=.97: return '#ffffff'
    # Neutralize warm paper and gray-blue editorial ink; never brighten a dark
    # colored block into a light one (it may contain white text).
    if light>.87:
        if sat<.35 or 0.045<hue<0.16 and light>.92:
            return '#ffffff' if light>.96 else '#e8e8ed'
        return hexrgb(colorsys.hls_to_rgb(hue,min(.96,max(.90,light+.01)),min(sat,.70)))
    if light<.25 and sat<.58:
        return INK
    if sat<.22 or (.49<hue<.69 and sat<.34):
        if light>.73:return LINE
        if light>.52:return '#86868b'
        if light>.36:return MUTED
        return '#515154' if light>.25 else INK
    # Color-bearing series retain hue and shade differences. The original hue
    # is continuous rather than snapped into buckets, to preserve legend keys.
    # Raise low-saturation accents, reduce excessive saturation, and keep white
    # text legible on darker fills. Tinted panels stay tinted.
    if light>.70:
        l=min(.92,light+.06);s=min(.64,max(.25,sat*.8))
    elif text:
        l=min(.36,light);s=min(.85,max(.43,sat))
    else:
        l=min(.47,light);s=min(.84,max(.44,sat))
        # Mid-tone yellow/orange requires slightly deeper values for contrast.
        if .07<hue<.2:l=min(l,.37)
    return hexrgb(colorsys.hls_to_rgb(hue,l,s))

def normalize_svg(source: str, path: str | Path = "") -> str:
    if f'data-visual-system="{VERSION}"' in source: return source
    # The old atlas has a book-cover-like dark header and ochre ribbon. Its
    # fixed template admits a stronger redesign than general SVG recoloring.
    sp=Path(path).as_posix()
    if sp=="atlas/map.svg" and '#102f39' in source:
        # The overview's eight colored group headers still require white labels.
        cut=source.find('<rect x="38" y="203"')
        assert cut!=-1,"Unexpected atlas overview layout"
        head=source[:cut].replace('height="171" fill="#102f39"','height="171" fill="#ffffff"')
        head=head.replace('fill="#fffdf6"','fill="#1d1d1f"').replace('fill="#a8dbd0"','fill="#6e6e73"').replace('fill="#ffd07a"','fill="#0066cc"')
        source=head+source[cut:]
    elif sp.startswith("images/") and '#102f39' in source and 'height="98" fill="#102f39"' in source:
        cut=source.find('<rect x="36" y="126"')
        if cut!=-1:
            head=source[:cut].replace('height="98" fill="#102f39"','height="98" fill="#ffffff"').replace('fill="#fffdf6"','fill="#1d1d1f"')
            source=head+source[cut:]
        source=source.replace('fill="#f8e6bf"','fill="#eaf3ff"')
    elif sp.startswith("atlas/") and '#102f39' in source and '#f6f3e9' in source:
        source=source.replace('height="163" fill="#102f39"','height="163" fill="#ffffff"')
        source=source.replace('height="92" fill="#f8e6bf"','height="92" fill="#eaf3ff"')
        source=source.replace('fill="#102f39"','fill="#1d1d1f"').replace('fill="#a8dbd0"','fill="#6e6e73"')
        source=source.replace('stroke="#ffd07a"','stroke="#0066cc"').replace('fill="#ffd07a"','fill="#0066cc"')
        source=re.sub(r'(<text\b[^>]*?)fill="#fffdf6"',r'\1fill="#1d1d1f"',source)
        source=source.replace('fill="#7a4418"','fill="#0066cc"').replace('fill="#cccfc6"','fill="#d2d2d7"')
        source=source.replace('fill="#455e65"','fill="#515154"')
        strip=re.search(r'<rect\b[^>]*?height="10"\s+fill="(#[0-9a-fA-F]{6})"',source)
        if strip:
            source=source.replace(strip[1],BLUE)
        source=re.sub(r'(<rect\b[^>]*?height="10"\s+fill=)"#[0-9a-fA-F]{6}"',r'\1"#f5f5f7"',source)
    # Old case and product templates put the takeaway in a large dark block.
    # Make this a neutral white card, with the same exact text and coordinates.
    if str(path).startswith(("visuals/","product-visuals/")):
        footer=re.search(r'<rect\b[^>]*?fill="#(?:153950|153C46|163C46)"[^>]*>',source,re.I)
        if footer:
            tail=source[footer.start():]
            tail=re.sub(r'fill="#(?:153950|153C46|163C46)"','fill="#ffffff"',tail,flags=re.I)
            tail=re.sub(r'stroke="#(?:153950|153C46|163C46|6A969F)"','stroke="#d2d2d7"',tail,flags=re.I)
            tail=re.sub(r'(<text\b[^>]*?)fill="(?:#FFFFFF|#fff|white)"',r'\1fill="#1d1d1f"',tail,flags=re.I)
            tail=re.sub(r'fill="#(?:A8D9CD|B7E9ED)"','fill="#0066cc"',tail,flags=re.I)
            tail=re.sub(r'fill="#(?:D8E9E5|E2F0EB)"','fill="#515154"',tail,flags=re.I)
            source=source[:footer.start()]+tail
    # No XML reserialization: SVG namespaces, relative URLs, CDATA, formulas,
    # IDs, text and path data remain byte-for-byte as supplied.
    is_first_surface=True
    def tag(match):
        nonlocal is_first_surface
        name=match['tag'].split(':')[-1]
        attrs=match['attrs']
        if name in ('image','feImage'):return match.group(0)
        bg=False
        if name=='rect' and is_first_surface:
            # Full-canvas plate is normally first rectangle at origin. Do not
            # classify a chart bar or a card located away from origin as paper.
            x=re.search(r'\bx=["\']([^"\']+)["\']',attrs);y=re.search(r'\by=["\']([^"\']+)["\']',attrs)
            bg=(x is None or x.group(1) in ('0','0.0','1','1.0')) and (y is None or y.group(1) in ('0','0.0','1','1.0'))
            is_first_surface=False
        def color(m):
            val=palette(m['val'],m['name'],text=name in ('text','tspan'),background=bg and m['name']=='fill')
            return m['name']+'='+m['q']+val+m['q']
        attrs=ATTR.sub(color,attrs)
        # Only rewrite color declarations inside style attributes, not URLs.
        def style(m):
            return 'style='+m[1]+STYLE.sub(lambda z:z['name']+z['sep']+palette(z['val'],z['name'],text=name in ('text','tspan')),m[2])+m[1]
        attrs=re.sub(r'\bstyle\s*=\s*(["\'])(.*?)\1',style,attrs,flags=re.S)
        attrs=FONTS.sub(f'font-family="{FONT}"',attrs)
        if name=='svg':
            attrs+=' '+f'data-visual-system="{VERSION}"'
            if 'font-family=' not in attrs:attrs+=f' font-family="{FONT}"'
        return '<'+match['tag']+attrs+'>'
    result=TAG.sub(tag,source)
    result=re.sub(r'(<style(?:\s[^>]*)?>)(.*?)(</style>)',lambda m:m[1]+STYLE.sub(lambda z:z['name']+z['sep']+palette(z['val'],z['name']),m[2])+m[3],result,flags=re.S)
    # Fail rather than quietly publishing invalid markup.
    ET.fromstring(result)
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=ROOT)
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    count=0
    for file in sorted(args.root.rglob('*.svg')):
        if not eligible(file.relative_to(args.root)):continue
        src=file.read_text(encoding='utf-8')
        new=normalize_svg(src,file.relative_to(args.root))
        count+=1
        if args.write and new!=src:file.write_text(new,encoding='utf-8')
    print(f'{VERSION}: {count} eligible vector figures; '+('written' if args.write else 'validated'))
if __name__=='__main__':main()
