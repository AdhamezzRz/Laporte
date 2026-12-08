"""Christmas box reel: real voiceover + captions + end card. Run: python3 build.py <workdir>"""
import os, sys, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
W = sys.argv[1]                       # scratch dir with src/xmas.mp4, real/vo.wav, real/music.mp3, layers/
SRC = f'{W}/src/xmas.mp4'; L = f'{W}/layers'; P = f'{W}/shots'; os.makedirs(P, exist_ok=True)
SRC_END = 50.55; FPS = 30; END = 79.6
GRADE = "eq=contrast=1.045:saturation=1.07:gamma=1.01,cas=strength=0.28"
run = lambda c: subprocess.run(c, check=True)

T_MAIN, T_MONT, T_CARD = 0.5, 0.26, 0.6
shots = [
 ('kb', 0.00, 3.35, 0.8, (1.00, 1.11), ((.5, .46), (.5, .42)), True),
 ('v', 3.35, 6.14, 41.0, 44.0),
 ('v', 6.14, 13.30, 44.0, 50.5),
 ('v', 13.30, 15.70, 2.6, 5.4),
 ('v', 15.70, 19.24, 7.0, 11.6),
 ('v', 19.24, 24.30, 14.8, 19.6),
 ('kb', 24.30, 28.86, 17.3, (1.02, 1.30), ((.5, .55), (.36, .60)), False),
 ('v', 28.86, 32.60, 19.7, 23.6),
 ('kb', 32.60, 36.28, 21.2, (1.02, 1.18), ((.5, .55), (.55, .62)), False),
 ('v', 36.28, 41.60, 23.8, 27.0),
 ('kb', 41.60, 45.86, 45.2, (1.24, 1.02), ((.5, .62), (.5, .5)), False),
 ('v', 45.86, 52.68, 26.5, 32.6),
 ('v', 52.68, 54.82, 32.6, 34.9),
 ('v', 54.82, 59.44, 34.9, 37.6),
 ('v', 59.44, 62.32, 37.6, 39.6),
]
mont = [(4.2, 5.1), (10.6, 11.5), (16.6, 17.5), (20.9, 21.8), (24.4, 25.3), (29.4, 30.3), (35.8, 36.7), (46.6, 48.4)]
t = 62.32; seg = (69.70 - 62.32 - 1.45) / 7
for i, (a, b) in enumerate(mont):
    d = seg if i < 7 else 1.45
    shots.append(('v', round(t, 3), round(t + d, 3), a, b)); t += d
shots.append(('card', 69.70, END))
trans = []
for i in range(len(shots) - 1):
    nxt = shots[i + 1]
    trans.append(T_CARD if nxt[0] == 'card' else (T_MONT if shots[i][1] >= 62.3 else T_MAIN))

def ease(x): return x * x * (3 - 2 * x)

def snow_layer(n, seed=7):
    r = random.Random(seed)
    return [dict(x=r.uniform(0, 1080), y=r.uniform(-1920, 1920), s=r.uniform(2.0, 6.5), v=r.uniform(40, 110),
                 a=r.uniform(.35, .85), ph=r.uniform(0, 6.28), sw=r.uniform(8, 26)) for _ in range(n)]
def draw_snow(img, flakes, tt):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for f in flakes:
        y = (f['y'] + f['v'] * tt) % 2000 - 40
        x = f['x'] + f['sw'] * math.sin(tt * 1.3 + f['ph'])
        s = f['s']; d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 250, 240, int(255 * f['a'])))
    lay = lay.filter(ImageFilter.GaussianBlur(1.2)); img.alpha_composite(lay)

def pipe(out, nframes, gen):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                          '-vf', f'{GRADE},format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '13', out], stdin=subprocess.PIPE)
    for k in range(nframes): p.stdin.write(gen(k).tobytes())
    p.stdin.close(); assert p.wait() == 0

def still(ts):
    f = f'{P}/still_{ts}.png'
    if not os.path.exists(f):
        run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ts), '-i', SRC, '-map', '0:v:0', '-frames:v', '1', '-vf', 'scale=1080:1920:flags=lanczos', f])
    return Image.open(f).convert('RGB')

def kb(img, z, cx, cy):
    hw, hh = 540 / z, 960 / z
    cx = min(max(cx * 1080, hw), 1080 - hw); cy = min(max(cy * 1920, hh), 1920 - hh)
    return img.transform((1080, 1920), Image.AFFINE, (1 / z, 0, cx - hw, 0, 1 / z, cy - hh), Image.BICUBIC)

files, lens = [], []
for i, sh in enumerate(shots):
    hin = trans[i - 1] / 2 if i > 0 else 0
    hout = trans[i] / 2 if i < len(shots) - 1 else 0
    oa, ob = sh[1] - hin, sh[2] + hout
    n = round((ob - oa) * FPS); out = f'{P}/s{i:02d}.mp4'
    files.append(out); lens.append(n / FPS)
    if sh[0] == 'v':
        k = (sh[4] - sh[3]) / (sh[2] - sh[1])
        sa, sb = max(0, sh[3] - hin * k), min(SRC_END, sh[4] + hout * k)
        f = (ob - oa) / (sb - sa)
        vf = f"setpts=(PTS-STARTPTS)*{f:.5f}," + ("framerate=fps=30:interp_start=0:interp_end=255:scene=100," if f > 1.12 else "fps=30,")
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{sa:.3f}', '-t', f'{sb - sa + 0.2:.3f}', '-i', SRC, '-map', '0:v:0', '-an',
             '-vf', vf + f"scale=1080:1920:flags=lanczos,setsar=1,{GRADE},format=yuv420p", '-frames:v', str(n),
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '13', '-threads', '3', out])
    elif sh[0] == 'kb':
        _, a, b, ts, (z0, z1), ((x0, y0), (x1, y1)), snow = sh
        img = still(ts); flakes = snow_layer(55) if snow else None
        def gen(k, img=img):
            e = ease(k / max(1, n - 1)); fr = kb(img, z0 + (z1 - z0) * e, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e)
            if flakes:
                fr = fr.convert('RGBA'); draw_snow(fr, flakes, k / FPS); fr = fr.convert('RGB')
            return fr
        pipe(out, n, gen)
    else:  # end card
        bgsrc = still(48.5).filter(ImageFilter.GaussianBlur(26)).convert('RGBA')
        lay = {x: Image.open(f'{L}/{x}.png').convert('RGBA') for x in ['k_shade', 'k_logo', 'k_title', 'k_price', 'k_offer', 'k_cta']}
        boxes = {x: lay[x].getbbox() for x in lay}
        flakes = snow_layer(70, 11)
        # appear times (output seconds), synced to the voice: price 70.35, offer 73.2, CTA 76.4
        cue = {'k_logo': 69.9, 'k_title': 70.0, 'k_price': 70.35, 'k_offer': 73.2, 'k_cta': 76.4}
        def gen(k):
            tt = oa + k / FPS
            fr = kb(bgsrc, 1.0 + 0.06 * (k / n), .5, .5).convert('RGBA')
            fr.alpha_composite(lay['k_shade'])
            for x, c in cue.items():
                p = min(1, max(0, (tt - c) / 0.45))
                if p <= 0: continue
                e = ease(p); bx = boxes[x]; part = lay[x].crop(bx)
                if x in ('k_price', 'k_offer'):
                    sc = 0.9 + 0.1 * e; w, h = part.size
                    part = part.resize((max(1, int(w * sc)), max(1, int(h * sc))), Image.BICUBIC)
                    pos = (bx[0] + (w - part.size[0]) // 2, bx[1] + (h - part.size[1]) // 2)
                else:
                    pos = (bx[0], bx[1] + int(18 * (1 - e)))
                if e < 1:
                    al = part.getchannel('A').point(lambda v, e=e: int(v * e)); part = part.copy(); part.putalpha(al)
                fr.alpha_composite(part, pos)
            draw_snow(fr, flakes, k / FPS)
            return fr.convert('RGB')
        pipe(out, n, gen)
    print('shot', i, sh[0], f'{sh[1]:.2f}-{sh[2]:.2f}', 'frames', n, flush=True)

# join with dissolves
fc = []; cur = '0:v'; acc = lens[0]
for i in range(1, len(files)):
    x = trans[i - 1]
    fc.append(f"[{cur}][{i}:v]xfade=transition=fade:duration={x}:offset={acc - x:.4f}[j{i}]"); cur = f'j{i}'; acc += lens[i] - x
print('joined length', round(acc, 3))
cmd = ['ffmpeg', '-v', 'error', '-y']
for f in files: cmd += ['-i', f]
cmd += ['-filter_complex', ';'.join(fc), '-map', f'[{cur}]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '13', '-threads', '3', f'{W}/joined.mp4']
run(cmd)
json.dump({'shots': [list(map(str, s)) for s in shots], 'len': acc}, open(f'{W}/edl.json', 'w'))
