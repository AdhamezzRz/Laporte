"""Client announcement visual for the rebrand message (WhatsApp / Instagram), 1080 x 1350."""
from brand2 import *

PHOTO = '../store/photos/hd/item_05.png'   # the client's own charcuterie board

EXTRA = f"""
@font-face{{font-family:'Inter';font-weight:500;src:url(../fonts/Inter-Medium.ttf) format('truetype')}}
@font-face{{font-family:'Naskh';font-weight:400;src:url(../fonts/NotoNaskhArabic-400.woff2) format('woff2')}}
.post{{background:radial-gradient(110% 75% at 50% 42%, {WI} 0%, {BU} 42%, {OX} 100%);color:{CR}}}
.frame{{position:absolute;inset:44px 44px 0 44px;border:1.5px solid {CR}55;border-bottom:0;border-radius:496px 496px 0 0}}
.door{{position:absolute;left:280px;top:376px;width:520px;height:536px}}
.door .ring{{position:absolute;inset:-14px -14px 0 -14px;border:2px solid {CR}aa;border-bottom:0;border-radius:274px 274px 0 0}}
.door .ring2{{position:absolute;inset:-28px -28px 0 -28px;border:1px solid {CR}55;border-bottom:0;border-radius:288px 288px 0 0}}
.door .pic{{position:absolute;inset:0;border-radius:260px 260px 0 0;overflow:hidden;box-shadow:inset 0 0 60px {OX}88}}
.door .pic img{{width:100%;height:100%;object-fit:cover;object-position:50% 48%;display:block}}
.leaf{{position:absolute;top:0;width:290px;height:560px;background:linear-gradient(90deg,{OX},{BU} 60%,{WI});box-shadow:0 0 0 1.5px {CR}66 inset}}
.leaf::after{{content:'';position:absolute;inset:26px 24px 40px 24px;border:1.5px solid {CR}55}}
.leaf.l{{left:0;transform-origin:0 50%;transform:rotateY(-74deg);border-radius:290px 0 0 0}}
.leaf.l::after{{border-radius:266px 0 0 0}}
.leaf.r{{right:0;transform-origin:100% 50%;transform:rotateY(74deg);border-radius:0 290px 0 0;background:linear-gradient(270deg,{OX},{BU} 60%,{WI})}}
.leaf.r::after{{border-radius:0 266px 0 0}}
.step{{position:absolute;left:214px;right:214px;top:912px;height:2px;background:{CR}aa}}
.step::before,.step::after{{content:'';position:absolute;top:-5px;width:12px;height:12px;border-radius:50%;background:{CR}}}
.step::before{{left:-6px}}.step::after{{right:-6px}}
.lab{{font-family:'Inter',sans-serif;font-weight:500;letter-spacing:.32em;text-transform:uppercase}}
.ar{{font-family:'Naskh',serif;direction:rtl}}
.tc{{left:0;right:0;text-align:center}}
"""

def html():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body>{symbols()}
<div class="post" id="ALaPorte_New_Look_1080x1350">
  <div class="frame"></div>
  <div class="abs tc" style="top:96px;display:flex;justify-content:center">{logo('full', CR, width=184)}</div>
  <div class="abs lab tc" style="top:306px;font-size:16px;opacity:.85">New identity · Same love</div>
  <div class="door">
    <div class="ring2"></div><div class="ring"></div>
    <div class="pic"><img src="{PHOTO}"></div>
  </div>
  <div class="step"></div>
  <div class="abs script tc" style="top:936px;font-size:112px">A new look</div>
  <div class="abs ci tc" style="top:1058px;font-size:50px;line-height:1">at the same door.</div>
  <div class="abs ar tc" style="top:1126px;font-size:40px;line-height:1.2;opacity:.95">نيو لوك… على نفس الباب</div>
  <div class="abs lab tc" style="top:1222px;font-size:16px;opacity:.8">Order online · @a.la.porte</div>
  <div class="abs" style="left:150px;top:430px">{sparkle(46, CR, 4)}</div>
  <div class="abs" style="right:150px;top:600px">{sparkle(30, CR, 5, 14)}</div>
  <div class="abs" style="left:180px;top:800px">{sparkle(22, CR, 6, -10)}</div>
  <div class="abs" style="right:168px;top:820px">{heart(38, CR, 5, 12)}</div>
  {GRAIN}
</div></body></html>'''

if __name__ == '__main__':
    open(os.path.join(HERE, 'announce.html'), 'w').write(html()); print('ok')
