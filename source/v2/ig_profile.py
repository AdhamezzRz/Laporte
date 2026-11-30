"""Instagram profile picture + highlight covers (line icons in the logo's drawing style)."""
from brand2 import *

SW = 8.5  # stroke width in a 200-unit icon box

ICONS = {
 'menu': '''<rect x="58" y="34" width="84" height="132" rx="10"/>
   <path d="M100 52 C96 46 86 47 86 55 C86 62 95 67 100 72 C105 67 114 62 114 55 C114 47 104 46 100 52 Z"/>
   <path d="M74 92 H126 M74 112 H126 M74 132 H110"/>''',
 'platters': '''<circle cx="100" cy="104" r="64"/><circle cx="100" cy="104" r="52" stroke-width="3"/>
   <path d="M80 92 C72 92 70 82 78 80 C86 78 90 86 84 90 C80 92 78 88 80 86"/>
   <circle cx="118" cy="84" r="8"/><circle cx="130" cy="98" r="8"/><circle cx="118" cy="104" r="8"/>
   <path d="M86 122 C96 112 112 112 120 126 C108 132 94 132 86 122 Z"/><path d="M90 124 L116 124" stroke-width="3"/>''',
 'gifts': '''<rect x="48" y="86" width="104" height="26" rx="4"/><rect x="56" y="112" width="88" height="56" rx="4"/>
   <path d="M100 86 V168"/>
   <path d="M100 86 C86 62 62 64 66 78 C69 88 88 88 100 86 Z"/><path d="M100 86 C114 62 138 64 134 78 C131 88 112 88 100 86 Z"/>''',
 'occasions': '''<path d="M98 132 C70 128 58 102 62 80 C66 54 90 40 110 46 C134 54 142 80 132 102 C124 120 112 132 98 132 Z"/>
   <path d="M94 132 L102 132 L98 140 Z"/><path d="M98 140 C90 152 108 160 98 174"/>
   <path d="M150 52 C151 60 153 62 160 63 C153 64 151 66 150 74 C149 66 147 64 140 63 C147 62 149 60 150 52 Z" stroke-width="4"/>''',
 'love': '''<path d="M100 160 C78 140 46 122 46 90 C46 68 62 56 78 56 C90 56 96 64 100 74 C104 64 110 56 122 56 C140 56 154 68 154 90 C154 122 122 140 100 160 Z"/>
   <path d="M152 36 C153 44 155 46 162 47 C155 48 153 50 152 58 C151 50 149 48 142 47 C149 46 151 44 152 36 Z" stroke-width="4"/>
   <path d="M44 150 C45 155 46 156 51 157 C46 158 45 159 44 164 C43 159 42 158 37 157 C42 156 43 155 44 150 Z" stroke-width="3.5"/>''',
 'order': '''<path d="M60 170 V86 C60 58 78 40 100 40 C122 40 140 58 140 86 V170"/><path d="M48 170 H152"/>
   <path d="M100 52 V170" stroke-width="4"/><circle cx="91" cy="112" r="4" fill="currentColor"/><circle cx="109" cy="112" r="4" fill="currentColor"/>
   <path d="M72 92 C72 74 84 62 94 60" stroke-width="3.5"/><path d="M128 92 C128 74 116 62 106 60" stroke-width="3.5"/>''',
}
LABELS = {'menu': 'Menu', 'platters': 'Platters', 'gifts': 'Gifts', 'occasions': 'Occasions', 'love': 'Love', 'order': 'Order'}

def icon(name, color, size):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 200 200" style="color:{color}" fill="none" stroke="{color}" '
            f'stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')

def cover(name, bg, fg):
    return f'''<div class="cv" id="cover_{name}_{'burgundy' if bg == BU else 'cream'}" style="width:1080px;height:1920px;background:{bg};position:relative;overflow:hidden">
  <div class="abs" style="left:100px;top:520px;width:880px;height:880px;border-radius:50%;box-shadow:inset 0 0 0 6px {fg}40"></div>
  <div class="abs center" style="left:0;right:0;top:520px;height:880px">{icon(name, fg, 600)}</div></div>'''

def profile(bg, fg, tag):
    return f'''<div class="cv" id="profile_{tag}" style="width:1080px;height:1080px;background:{bg};position:relative;overflow:hidden">
  <div class="abs center" style="left:0;right:0;top:0;bottom:0;padding-bottom:10px">{logo('full', fg, width=640)}</div></div>'''

if __name__ == '__main__':
    parts = [profile(BU, CR, 'burgundy'), profile(CR, BU, 'cream')]
    parts += [cover(n, BU, CR) for n in ICONS] + [cover(n, CR, BU) for n in ICONS]
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.cv{{margin-bottom:20px}}</style></head>'
            f'<body>{symbols()}{"".join(parts)}</body></html>')
    open(os.path.join(HERE, 'ig_profile.html'), 'w').write(html); print('ok')
