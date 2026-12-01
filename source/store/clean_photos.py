"""Crop chat/Instagram UI, soften private content (faces, names, personal cards, old-logo stickers),
gentle warm grade. Food is never altered. Outputs photos/clean/<name>.jpg"""
import os
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = os.path.join(HERE, 'photos'), os.path.join(HERE, 'photos', 'clean')
os.makedirs(OUT, exist_ok=True)

CROP = {
 '01': (14, 10, 710, 935), '01_b': (14, 14, 740, 945), '02': (16, 12, 790, 940),
 '03': (20, 60, 840, 915), '04': (12, 40, 828, 895), '05': (12, 50, 840, 865),
 '06': (12, 12, 842, 910), '07': (18, 18, 728, 950), '08': (18, 25, 845, 920),
 '09': (18, 65, 780, 950), '10': (16, 60, 762, 920), '11_a': (12, 70, 842, 880),
 '11_b': (12, 62, 842, 845), '12_large': (14, 65, 845, 835), '12_medium': (14, 10, 845, 825),
 '12_small': (14, 60, 845, 900), '13': (16, 60, 850, 875),
}
# regions to soften (original-image coordinates); (x0, y0, x1, y1, strength)
SOFT = {
 '01': [(246, 505, 324, 600, 14), (428, 428, 538, 518, 9)],
 '01_b': [(255, 555, 350, 690, 14), (458, 508, 558, 592, 9)],
 '02': [(310, 462, 438, 565, 14), (578, 450, 660, 525, 14)],
 '11_a': [(222, 265, 335, 350, 14), (535, 262, 645, 355, 14), (98, 375, 245, 570, 14), (125, 560, 252, 702, 14),
          (640, 375, 772, 470, 14), (645, 450, 762, 560, 14), (628, 540, 748, 652, 14), (395, 505, 500, 640, 14),
          (398, 262, 482, 345, 9)],
 '11_b': [(70, 290, 205, 375, 14), (80, 345, 218, 452, 14), (100, 435, 228, 532, 14), (105, 510, 238, 632, 14),
          (650, 310, 782, 402, 14), (620, 360, 752, 472, 14), (610, 430, 738, 542, 14), (598, 520, 722, 662, 14),
          (375, 465, 485, 600, 14), (380, 265, 460, 345, 9)],
 '12_large': [(172, 125, 340, 300, 9), (440, 148, 630, 335, 14), (432, 440, 530, 612, 14)],
 '12_medium': [(222, 15, 395, 265, 9), (465, 115, 685, 300, 14), (348, 355, 445, 425, 6), (555, 355, 640, 405, 6),
               (330, 575, 385, 620, 6), (540, 560, 595, 610, 6)],
 '12_small': [(518, 402, 590, 455, 6), (480, 515, 515, 570, 6)],
}

def soften(im, box, radius):
    x0, y0, x1, y1 = box
    blurred = im.filter(ImageFilter.GaussianBlur(radius))
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((x0, y0, x1, y1), radius=8, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(4))
    return Image.composite(blurred, im, mask)

def grade(im):
    im = ImageEnhance.Contrast(im).enhance(1.03)
    im = ImageEnhance.Color(im).enhance(0.97)
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * 1.015 + 1))); b = b.point(lambda v: int(v * 0.975))
    return Image.merge('RGB', (r, g, b))

for key, box in CROP.items():
    im = Image.open(os.path.join(SRC, f'item_{key}_raw.jpg')).convert('RGB')
    for (x0, y0, x1, y1, s) in SOFT.get(key, []):
        im = soften(im, (x0, y0, x1, y1), s)
    im = grade(im.crop(box))
    im.save(os.path.join(OUT, f'item_{key}.jpg'), quality=95)
    print(key, im.size)
