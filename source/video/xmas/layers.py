"""Caption pills + end-card layers for the Christmas box video (rendered with Playwright)."""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'v2'))
from brand2 import OX, BU, WI, CR, logo, symbols, sparkle, heart
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = '../../fonts'
GOLD = '#f6cf7a'

# (start, end, text) — output-time seconds; English runs are auto-highlighted
CAPS = [
 (0.45, 2.85, 'أحلى حاجة في الهدايا مش بس شكلها…'),
 (2.85, 6.05, 'لكن التفاصيل الصغيرة اللي بتخليها مميزة'),
 (6.10, 9.60, 'استقبلوا معانا الـ Christmas & New Year Box بتاعنا'),
 (9.60, 13.25, 'علشان يضيف لمسة من البهجة والـ festive spirit لاحتفالاتكم'),
 (13.30, 16.42, 'اخترنا a unique Christmas Tree platter'),
 (16.42, 19.20, 'عشان نملاها with these delightful chocolates'),
 (19.24, 21.86, 'وطبعاً منسيناش الـ Christmas mug'),
 (21.86, 24.26, 'في red box… very elegant & joyful'),
 (24.30, 26.50, 'ومعاه كمان matching spoon'),
 (26.50, 28.82, 'علشان كل تفصيلة تبقى متناسقة'),
 (28.86, 32.30, 'وضفنا كمان Christmas notebook مع Santa pen'),
 (32.30, 36.20, 'علشان نبدأ السنة الجديدة بأفكار وذكريات حلوة'),
 (36.28, 38.94, 'وطبعاً ما ينفعش الكريسماس من غير الـ Christmas cookies'),
 (38.94, 41.55, 'بأشكالها وألوانها المبهجة'),
 (41.60, 45.40, 'ومنها كوكيز مخصوصة للاحتفال بـ 2027'),
 (45.86, 47.94, 'وضفنا a little Christmas bag'),
 (47.94, 51.08, 'مليانة fluffy marshmallows & delicious Biscoff'),
 (51.08, 52.64, 'to sweeten your holidays!'),
 (52.68, 54.78, 'ده غير الـ gingerbread man cookie'),
 (54.82, 57.78, 'ومش ممكن ننسى أبداً الـ classic round lollipop'),
 (57.78, 59.40, 'اللي كلنا بنحبها'),
 (59.44, 62.28, 'ومعاها الـ candy cane lollipop بتاعة سانتا'),
 (62.32, 65.60, 'كل تفصيلة في البوكس معمولة علشان تجمع بين'),
 (65.60, 69.50, 'sweetness, style & a little Christmas magic'),
]

def mark(t):
    return re.sub(r"([A-Za-z0-9][A-Za-z0-9 ,&'!.%-]*[A-Za-z0-9!])", r'<span class="en">\1</span>', t)

CSS = f"""
@font-face{{font-family:'Cairo';font-weight:200 1000;src:url({FONTS}/Cairo-arabic.woff2) format('woff2');unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F}}
@font-face{{font-family:'Cairo';font-weight:200 1000;src:url({FONTS}/Cairo-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122}}
@font-face{{font-family:'Vladimir';src:url({FONTS}/VladimirScript-fixed.ttf) format('truetype')}}
@font-face{{font-family:'CormB';font-weight:600;src:url({FONTS}/CormorantGaramond-600.woff2) format('woff2')}}
@font-face{{font-family:'Corm';font-style:italic;font-weight:500;src:url({FONTS}/CormorantGaramond-500i.woff2) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:500;src:url({FONTS}/Inter-Medium.ttf) format('truetype')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:transparent;-webkit-font-smoothing:antialiased;width:1080px}}
.wrap{{width:1080px;display:flex;justify-content:center;padding:18px 0;margin-bottom:10px}}
.cap{{max-width:900px;padding:12px 34px 18px;border-radius:34px;background:rgba(59,0,12,.80);
     box-shadow:0 10px 30px rgba(0,0,0,.28), inset 0 0 0 1.5px rgba(242,229,197,.22);
     color:{CR};font-family:'Cairo',sans-serif;font-weight:700;font-size:46px;line-height:1.45;text-align:center;direction:rtl}}
.cap .en{{color:{GOLD};font-weight:700;unicode-bidi:isolate}}
.L{{width:1080px;height:1920px;position:relative;overflow:hidden;margin-bottom:10px}}
.abs{{position:absolute}} .tc{{left:0;right:0;text-align:center}}
.script{{font-family:'Vladimir',cursive;line-height:1}}
.lab{{font-family:'Inter',sans-serif;font-weight:500;letter-spacing:.32em;text-transform:uppercase}}
"""

def html():
    caps = ''.join(f'<div class="wrap" id="cap{i:02d}"><div class="cap">{mark(t)}</div></div>' for i, (_, _, t) in enumerate(CAPS))
    card = f'''
<div class="L" id="k_shade" style="background:radial-gradient(120% 70% at 50% 42%, {WI}d9 0%, {BU}e6 48%, {OX}f2 100%)">
  <div class="abs" style="inset:70px 70px 0 70px;border:1.5px solid {CR}55;border-bottom:0;border-radius:470px 470px 0 0"></div>
</div>
<div class="L" id="k_logo"><div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center">{logo('full', CR, width=250)}</div></div>
<div class="L" id="k_title">
  <div class="abs script tc" style="top:640px;font-size:104px;color:{CR}">Christmas <span style="font-family:'Corm',serif;font-style:italic;font-size:80px">&amp;</span> New Year</div>
  <div class="abs lab tc" style="top:770px;font-size:24px;color:{CR};opacity:.85">The festive box</div>
</div>
<div class="L" id="k_price">
  <div class="abs tc" style="top:860px;font-family:'CormB',serif;font-weight:600;font-size:210px;font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1;line-height:1;color:{CR};letter-spacing:-.01em">1,500</div>
  <div class="abs lab tc" style="top:1075px;font-size:30px;color:{GOLD}">EGP only</div>
</div>
<div class="L" id="k_offer">
  <div class="abs" style="left:190px;right:190px;top:1170px;height:150px;border-radius:75px;background:{GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 14px 40px rgba(0,0,0,.3)">
    <div style="font-family:'CormB',serif;font-weight:600;font-size:76px;font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1;line-height:.9;color:{OX}">+25% OFF</div>
    <div class="lab" style="font-size:19px;color:{OX};margin-top:8px">on the second box</div>
  </div>
</div>
<div class="L" id="k_cta">
  <div class="abs ci tc" style="top:1390px;font-family:'Corm',serif;font-style:italic;font-size:54px;color:{CR}">Order now — we deliver happiness</div>
  <div class="abs lab tc" style="top:1478px;font-size:26px;color:{CR};opacity:.9">@a.la.porte</div>
  <div class="abs" style="left:96px;top:1402px">{sparkle(34, CR, 5)}</div>
  <div class="abs" style="right:92px;top:1408px">{heart(36, CR, 5, 12)}</div>
</div>'''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{symbols()}{caps}{card}</body></html>'

if __name__ == '__main__':
    open(os.path.join(HERE, 'layers.html'), 'w').write(html())
    json.dump([[a, b] for a, b, _ in CAPS], open(os.path.join(HERE, 'caps.json'), 'w'))
    print('ok', len(CAPS))
