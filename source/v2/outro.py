"""Video outro layers (1080x1920) for the soft edit: background, logo, lines, sparkles — rendered as separate PNGs."""
from brand2 import *

EXTRA = f"""
@font-face{{font-family:'Inter';font-weight:500;src:url(../fonts/Inter-Medium.ttf) format('truetype')}}
body{{background:transparent}}
.L{{width:1080px;height:1920px;position:relative;overflow:hidden;margin-bottom:20px}}
.bg{{background:radial-gradient(120% 70% at 50% 44%, {WI} 0%, {BU} 45%, {OX} 100%)}}
.frame{{position:absolute;inset:70px 70px 0 70px;border:1.5px solid {CR}50;border-bottom:0;border-radius:470px 470px 0 0}}
.lab{{font-family:'Inter',sans-serif;font-weight:500;letter-spacing:.34em;text-transform:uppercase;color:{CR}}}
.tc{{left:0;right:0;text-align:center;color:{CR}}}
.rule{{position:absolute;left:390px;width:300px;height:1.5px;background:{CR}99}}
"""

def html():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body>{symbols()}
<div class="L bg" id="o_bg"><div class="frame"></div>{GRAIN}</div>
<div class="L" id="o_logo"><div class="abs" style="left:0;right:0;top:600px;display:flex;justify-content:center">{logo('full', CR, width=330)}</div></div>
<div class="L" id="o_line1">
  <div class="rule" style="top:1010px"></div>
  <div class="abs script tc" style="top:1070px;font-size:108px">We deliver happiness</div>
</div>
<div class="L" id="o_line2">
  <div class="abs lab tc" style="top:1250px;font-size:26px;opacity:.9">@a.la.porte</div>
  <div class="abs lab tc" style="top:1300px;font-size:18px;opacity:.65">Order online · Delivered to your door</div>
</div>
<div class="L" id="o_spark">
  <div class="abs" style="left:190px;top:520px">{sparkle(54, CR, 4)}</div>
  <div class="abs" style="right:190px;top:760px">{sparkle(34, CR, 5, 14)}</div>
  <div class="abs" style="left:250px;top:1440px">{sparkle(26, CR, 6, -10)}</div>
  <div class="abs" style="right:240px;top:1420px">{heart(42, CR, 5, 12)}</div>
</div>
</body></html>'''

if __name__ == '__main__':
    open(os.path.join(HERE, 'outro.html'), 'w').write(html()); print('ok')
