"""À La Porte — PDF menu (A4 portrait, 10 pages). Python -> HTML -> Chromium PDF.
Run: python3 menu_pdf.py && node render_menu.js"""
import os, sys, json
import segno
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))            # products.py (copy, photos per item)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'v2'))  # brand2.py (logo, palette, doodles)
from brand2 import OX, BU, WI, CR, symbols, logo, sparkle, heart
from products import ITEMS

MENU = {it['n']: it for it in json.load(open(os.path.join(HERE, '..', 'menu.json')))['items']}
LINK = 'https://kliktick.com/a-la-porte'
HANDLE = '@a.la.porte'
F = '../../fonts/'

def money(v): return f'{v:,}'
def rows_for(n):
    m = MENU[n]
    return m.get('variants') or [[None, m['price']]]

CSS = f"""
@font-face{{font-family:'Vladimir';src:url({F}VladimirScript-fixed.ttf) format('truetype')}}
@font-face{{font-family:'Corm';font-weight:500;src:url({F}CormorantGaramond-500.woff2) format('woff2')}}
@font-face{{font-family:'Corm';font-weight:500;font-style:italic;src:url({F}CormorantGaramond-500i.woff2) format('woff2')}}
@font-face{{font-family:'Corm';font-weight:600;src:url({F}CormorantGaramond-600.woff2) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:500;src:url({F}Inter-Medium.ttf) format('truetype')}}
@page{{size:210mm 297mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:#8a8a8a;-webkit-font-smoothing:antialiased}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page;background:{CR};color:{BU}}}
.page.dark{{background:radial-gradient(120% 80% at 50% 30%, {BU} 0%, {OX} 100%);color:{CR}}}
.abs{{position:absolute}}
.script{{font-family:'Vladimir',cursive;line-height:1;font-weight:400}}
.serif{{font-family:'Corm',serif;font-weight:600;line-height:1.02;letter-spacing:-.005em}}
body{{font-variant-numeric:lining-nums}}
.copy{{font-family:'Corm',serif;font-weight:500;font-size:12.6pt;line-height:1.34}}
.it{{font-family:'Corm',serif;font-weight:500;font-style:italic}}
.lab{{font-family:'Inter',sans-serif;font-weight:500;font-size:6.6pt;letter-spacing:.32em;text-transform:uppercase;line-height:1.5}}
.num{{font-family:'Inter',sans-serif;font-weight:500;font-feature-settings:'tnum'}}

/* running header and footer */
.ph{{position:absolute;left:18mm;right:18mm;top:15mm;display:flex;align-items:flex-end;justify-content:space-between;padding-bottom:3.5mm;border-bottom:.25mm solid {BU}55}}
.ph .chap{{font-size:35pt;padding:0 2mm 0 .5mm}}
.pf{{position:absolute;left:18mm;right:18mm;bottom:10mm;display:flex;align-items:center;justify-content:space-between}}
.pf .mid{{position:absolute;left:50%;transform:translateX(-50%);display:flex}}

/* item blocks */
.items{{position:absolute;left:18mm;right:18mm;top:41mm;display:grid;gap:7mm}}
.item{{display:grid;grid-template-columns:88mm 1fr;gap:12mm;align-items:center;height:113mm}}
.item.flip{{grid-template-columns:1fr 88mm}}
.item.flip .pic{{order:2}}
.pic{{position:relative;width:88mm;height:108mm}}
.pic::before{{content:'';position:absolute;inset:-2.4mm -2.4mm 0 -2.4mm;border:.25mm solid {BU}88;border-bottom:0;border-radius:46.4mm 46.4mm 0 0}}
.arch{{position:absolute;inset:0;border-radius:44mm 44mm 0 0;overflow:hidden;background:{WI}}}
.arch img,.inset img,.mini img{{width:100%;height:100%;object-fit:cover;display:block}}
.inset{{position:absolute;width:36mm;height:36mm;border-radius:50%;overflow:hidden;border:1.5mm solid {CR};bottom:-5mm;right:-9mm;background:{WI}}}
.item.flip .inset{{right:auto;left:-9mm}}
.txt{{display:grid;gap:3.1mm;align-content:center}}
.txt h2{{font-size:27pt}}
.meta{{display:flex;gap:3mm;align-items:center;opacity:.82}}
.meta i{{width:7mm;height:.25mm;background:currentColor;display:block}}
.price{{display:flex;align-items:baseline;gap:2.4mm;margin-top:.6mm}}
.price b{{font-family:'Corm',serif;font-weight:600;font-size:27pt;line-height:1}}
.price .lab{{font-size:7.4pt}}
.row{{display:flex;align-items:baseline;gap:2mm;font-family:'Corm',serif;font-weight:500;font-size:12.6pt;line-height:1.25}}
.row .dots{{flex:1;border-bottom:.3mm dotted currentColor;opacity:.55;transform:translateY(-1mm)}}
.row .num{{font-size:9pt;letter-spacing:.04em}}
.extra{{display:grid;gap:1.3mm;padding-top:3mm;border-top:.25mm solid {BU}44}}
.extra .lab{{margin-bottom:.6mm}}
.vars{{display:grid;gap:1.6mm}}
.vars .row{{font-size:14.5pt;font-weight:600}}
.vars .row .num{{font-size:10.5pt}}

/* three sizes in a row (breakfast basket) */
.trio{{height:118mm;display:grid;grid-template-rows:auto 1fr;gap:5mm}}
.trio .head{{display:grid;grid-template-columns:70mm 1fr;gap:10mm;align-items:end}}
.trio .head h2{{font-size:27pt;margin-top:2.5mm}}
.minis{{display:grid;grid-template-columns:repeat(3,1fr);gap:7mm;align-items:start}}
.mini{{display:grid;gap:2.2mm;justify-items:center;text-align:center;align-content:start}}
.mini .arch{{position:relative;inset:auto;width:100%;height:66mm;border-radius:27mm 27mm 0 0;margin-bottom:1.6mm}}
.mini b{{font-family:'Corm',serif;font-weight:600;font-size:15pt;line-height:1}}

/* price list */
.card{{position:absolute;inset:13mm;border:.3mm solid {BU}}}
.card::before{{content:'';position:absolute;inset:2.2mm;border:.2mm solid {BU}99}}
.list{{position:absolute;left:38mm;right:38mm;top:78mm;display:grid;gap:4.05mm}}
.li{{display:grid;grid-template-columns:9mm 1fr;align-items:baseline}}
.li .n{{font-family:'Inter';font-weight:500;font-size:6.6pt;letter-spacing:.14em;opacity:.7}}
.li .row{{font-size:15.5pt;font-weight:600}}
.li .row .num{{font-size:10pt}}
.li .sub{{grid-column:2;font-family:'Inter';font-weight:500;font-size:6.3pt;letter-spacing:.16em;text-transform:uppercase;opacity:.72;margin-top:.7mm}}

/* extras panel */
.panel{{position:absolute;left:18mm;right:18mm;top:168mm;height:101mm;border-radius:4mm;background:{BU};color:{CR};padding:11mm 14mm;display:grid;grid-template-columns:62mm 1fr;gap:12mm;align-items:center}}
.panel .row{{font-size:15pt;font-weight:600;line-height:1.2}}
.panel .row .num{{font-size:10.5pt}}
.panel .rows{{display:grid;gap:3.4mm}}
.panel .sub{{font-family:'Inter';font-weight:500;font-size:6.1pt;letter-spacing:.16em;text-transform:uppercase;opacity:.72;margin-top:.6mm}}

/* order page */
.steps{{position:absolute;left:24mm;right:24mm;top:86mm;display:grid;grid-template-columns:repeat(3,1fr);gap:9mm;text-align:center}}
.step{{display:grid;gap:2.8mm;justify-items:center}}
.step .k{{width:11mm;height:11mm;border:.25mm solid {CR}aa;border-radius:50%;display:grid;place-items:center;font-family:'Corm',serif;font-weight:600;font-size:13pt}}
.step h3{{font-family:'Corm',serif;font-weight:600;font-size:17pt;line-height:1.05}}
.step p{{font-family:'Corm',serif;font-weight:500;font-size:11.6pt;line-height:1.32;opacity:.9}}
.qr{{background:{CR};padding:3.2mm;border-radius:1.6mm;display:block}}
.qr svg{{display:block;width:34mm;height:34mm}}
"""

def img(k): return f'<img src="img/item_{k}.jpg" alt="">'

def header(chap, a, b=None):
    rng = f'N° {a:02d}' + (f' — {b:02d}' if b else '')
    return f'<div class="ph"><div class="chap script">{chap}</div><div class="lab" style="padding-bottom:2mm">{rng}</div></div>'

def footer(no, dark=False):
    c = CR if dark else BU
    return (f'<div class="pf"><span class="lab">{HANDLE}</span><span class="mid">{logo("word", c, width=58)}</span>'
            f'<span class="lab">{no:02d}</span></div>')

def row(name, value, plus=False):
    return f'<div class="row"><span>{name}</span><span class="dots"></span><span class="num">{"+ " if plus else "EGP "}{money(value)}</span></div>'

def text_block(it):
    n = it['n']; m = MENU[n]; out = []
    kind = {'Sweets': 'Sweets', 'Tray': 'Tray', 'Platter': 'Platter', 'Basket': 'Basket'}[it['type']]
    size = f'<i></i><span class="lab">{m["size"]}</span>' if m.get('size') else ''
    out.append(f'<div class="meta"><span class="lab">N° {n:02d} · {kind}</span>{size}</div>')
    out.append(f'<h2 class="serif">{it["title"]}</h2>')
    out.append(f'<p class="copy">{it["desc"][0]}</p>')
    if len(it['desc']) > 1 and len(it['desc'][1]) <= 62:
        out.append(f'<p class="copy it" style="margin-top:-1.2mm">{it["desc"][1]}</p>')
    rs = rows_for(n)
    if len(rs) == 1:
        out.append(f'<div class="price"><span class="lab">EGP</span><b>{money(rs[0][1])}</b></div>')
    else:
        out.append('<div class="vars">' + ''.join(row(a, b) for a, b in rs) + '</div>')
    if m.get('addons'):
        out.append('<div class="extra"><span class="lab">Make it extra</span>' + ''.join(row(a, b, True) for a, b in m['addons']) + '</div>')
    return '<div class="txt">' + ''.join(out) + '</div>'

def item(it, flip=False, pos='50% 50%'):
    ph = it['photos']
    inset = f'<div class="inset">{img(ph[1])}</div>' if len(ph) > 1 else ''
    pic = f'<div class="pic"><div class="arch">{img(ph[0]).replace("<img", f"<img style=\"object-position:{pos}\"")}</div>{inset}</div>'
    return f'<div class="item{" flip" if flip else ""}">{pic}{text_block(it)}</div>'

BY = {it['n']: it for it in ITEMS}
POS = {1: '50% 60%', 2: '50% 62%', 7: '50% 45%', 9: '50% 40%', 10: '50% 55%'}

def page_items(no, chap, a, b):
    body = item(BY[a], False, POS.get(a, '50% 50%')) + item(BY[b], True, POS.get(b, '50% 50%'))
    return f'<section class="page">{header(chap, a, b)}<div class="items">{body}</div>{footer(no)}</section>'

def cover():
    return f'''<section class="page dark">
  <div class="abs" style="inset:11mm 11mm 0 11mm;border:.3mm solid {CR}66;border-bottom:0;border-radius:94mm 94mm 0 0"></div>
  <div class="abs" style="left:0;right:0;top:36mm;display:flex;justify-content:center">{logo('full', CR, width=196)}</div>
  <div class="abs" style="left:57mm;top:104mm;width:96mm;height:112mm">
    <div class="abs" style="inset:-2.6mm -2.6mm 0 -2.6mm;border:.25mm solid {CR}99;border-bottom:0;border-radius:50.6mm 50.6mm 0 0"></div>
    <div class="arch" style="border-radius:48mm 48mm 0 0">{img('05')}</div>
  </div>
  <div class="abs script" style="left:0;right:0;top:197mm;text-align:center;font-size:92pt;text-shadow:0 1.2mm 5mm {OX}cc">Le Menu</div>
  <div class="abs lab" style="left:0;right:0;top:238mm;text-align:center;font-size:7.6pt">Platters · Trays · Gift boxes</div>
  <div class="abs it" style="left:0;right:0;top:250mm;text-align:center;font-size:17pt">We deliver happiness.</div>
  <div class="abs lab" style="left:0;right:0;bottom:13mm;text-align:center;opacity:.8">Handmade to order · Delivered to your door</div>
  <div class="abs" style="left:34mm;top:96mm">{sparkle(34, CR, 4)}</div>
  <div class="abs" style="right:31mm;top:132mm">{sparkle(22, CR, 5, 12)}</div>
  <div class="abs" style="left:39mm;top:186mm">{sparkle(18, CR, 5, -8)}</div>
  <div class="abs" style="right:36mm;top:190mm">{heart(26, CR, 5, 14)}</div>
</section>'''

def glance():
    lis = []
    for it in ITEMS:
        n = it['n']; m = MENU[n]; rs = rows_for(n)
        frm = '<span class="lab" style="font-size:5.6pt;margin-right:1.4mm">from</span>' if len(rs) > 1 else ''
        price = min(v for _, v in rs)
        sub = ' · '.join(x for x in [it['type'], m.get('size') if len(rs) == 1 else ' / '.join(a for a, _ in rs)] if x)
        lis.append(f'<div class="li"><span class="n">{n:02d}</span><div class="row"><span>{it["title"]}</span><span class="dots"></span>'
                   f'<span class="num">{frm}{money(price)}</span></div><div class="sub">{sub}</div></div>')
    return f'''<section class="page"><div class="card"></div>
  <div class="abs" style="left:0;right:0;top:27mm;display:flex;justify-content:center">{logo('icon', BU, width=92)}</div>
  <div class="abs script" style="left:0;right:0;top:42mm;text-align:center;font-size:54pt">Le Menu</div>
  <div class="abs lab" style="left:0;right:0;top:65mm;text-align:center">At a glance · Prices in Egyptian pounds</div>
  <div class="list">{''.join(lis)}</div>
  <div class="abs it" style="left:0;right:0;bottom:22.5mm;text-align:center;font-size:12.5pt">Every tray is made to order. Tell us the occasion and we will style it to match.</div>
</section>'''

def gifts(no):
    it = BY[12]; m = MENU[12]
    minis = ''.join(f'<div class="mini"><div class="arch">{img("12_" + a.lower())}</div><span class="lab">{a}</span><b>EGP {money(v)}</b></div>'
                    for a, v in m['variants'])
    trio = f'''<div class="trio"><div class="head">
      <div><div class="meta"><span class="lab">N° 12 · Basket</span></div><h2 class="serif">{it['title']}</h2></div>
      <p class="copy">{it['desc'][0]}</p></div><div class="minis">{minis}</div></div>'''
    first = item(BY[11], False).replace('class="item"', 'class="item" style="height:104mm"').replace('class="pic"', 'class="pic" style="height:99mm"')
    return f'<section class="page">{header("To gift", 11, 12)}<div class="items" style="gap:6mm">{first}{trio}</div>{footer(no)}</section>'

def extras(no):
    it = BY[13]
    rows = [('Smoked salmon', 450, 'Trays, heart and letter platters'), ('Balloon', 150, 'Trays, heart and letter platters'),
            ('Mini cake', 150, 'Trays, heart and letter platters'), ('Cake', 900, 'Large tray'), ('Fruit platter', 250, 'Large tray')]
    body = ''.join(f'<div>{row(a, b, True)}<div class="sub">{c}</div></div>' for a, b, c in rows)
    return f'''<section class="page">{header('Fruit, and a little extra', 13)}
  <div class="items">{item(it, False)}</div>
  <div class="panel"><div style="display:grid;gap:4mm">
      <span class="lab">Make it extra</span>
      <div class="script" style="font-size:33pt;line-height:1;white-space:nowrap">A little<br>something more</div>
      <p class="copy" style="font-size:11.6pt;opacity:.9">Add-ons for the N° 01, 02, 03 and 07. Ask us when you order.</p>
    </div><div class="rows">{body}</div></div>
  {footer(no)}</section>'''

def order(no):
    q = segno.make(LINK, error='m', micro=False).svg_inline(dark=BU, light=None, border=0, omitsize=True, scale=4)
    steps = [('1', 'Choose your tray', 'Pick a platter, tray or basket from the menu, then add a little something extra.'),
             ('2', 'Tell us the occasion', 'A birthday, a letter, a colour, a note. We arrange it by hand, made to order.'),
             ('3', 'Knock, knock', 'It arrives at the door, ready for the table or for someone you love.')]
    st = ''.join(f'<div class="step"><span class="k">{k}</span><h3>{t}</h3><p>{p}</p></div>' for k, t, p in steps)
    iw = 96  # mm, serving hand
    return f'''<section class="page dark">
  <div class="abs" style="inset:11mm 11mm 0 11mm;border:.3mm solid {CR}55;border-bottom:0;border-radius:94mm 94mm 0 0"></div>
  <div class="abs lab" style="left:0;right:0;top:41mm;text-align:center">How to order</div>
  <div class="abs serif" style="left:0;right:0;top:48mm;text-align:center;font-size:30pt">From our hands</div>
  <div class="abs script" style="left:0;right:0;top:60mm;text-align:center;font-size:40pt">to your door.</div>
  <div class="steps">{st}</div>
  <div class="abs" style="left:0;right:0;top:140mm;display:grid;justify-items:center">
    <span class="lab" style="margin-bottom:4mm">Scan to order and follow</span>
    <span class="qr">{q}</span>
    <div style="margin-top:1.2mm">{logo('icon', CR, width=iw * 3.7795)}</div>
  </div>
  <div class="abs serif" style="left:0;right:0;top:246mm;text-align:center;font-size:20pt">{HANDLE}</div>
  <div class="abs lab" style="left:0;right:0;top:256.5mm;text-align:center;opacity:.85">Instagram · Facebook</div>
  <div class="abs script" style="left:0;right:0;bottom:15mm;text-align:center;font-size:27pt">See you at the door.</div>
  <div class="abs" style="left:36mm;top:150mm">{sparkle(26, CR, 4)}</div>
  <div class="abs" style="right:38mm;top:170mm">{sparkle(18, CR, 5, 10)}</div>
  <div class="abs" style="right:44mm;top:214mm">{heart(22, CR, 5, 14)}</div>
</section>'''

if __name__ == '__main__':
    pages = [cover(), glance(),
             page_items(3, 'The trays', 1, 2), page_items(4, 'The hearts', 3, 4), page_items(5, 'To share', 5, 6),
             page_items(6, 'The letters', 7, 8), page_items(7, 'Fresh and sweet', 9, 10), gifts(8), extras(9), order(10)]
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>À La Porte — Menu</title><style>{CSS}</style></head>'
            f'<body>{symbols()}{"".join(pages)}</body></html>')
    open(os.path.join(HERE, 'menu.html'), 'w').write(html); print('pages', len(pages))
