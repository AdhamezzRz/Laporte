"""Crop chat/Instagram UI and apply a gentle warm grade. Photos are otherwise left as they are
(the owner asked for no blurring). Outputs photos/clean/<name>.jpg"""
import os
from PIL import Image, ImageEnhance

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
def grade(im):
    im = ImageEnhance.Contrast(im).enhance(1.03)
    im = ImageEnhance.Color(im).enhance(0.97)
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * 1.015 + 1))); b = b.point(lambda v: int(v * 0.975))
    return Image.merge('RGB', (r, g, b))

for key, box in CROP.items():
    im = Image.open(os.path.join(SRC, f'item_{key}_raw.jpg')).convert('RGB')
    im = grade(im.crop(box))
    im.save(os.path.join(OUT, f'item_{key}.jpg'), quality=95)
    print(key, im.size)
