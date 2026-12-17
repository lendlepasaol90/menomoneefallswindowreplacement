"""Crop slightly, resize and convert source JPEGs to WebP.
Usage: python3 src/optimize_images.py <dir with NN.jpg sources>"""
import sys, os
from PIL import Image, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
from images import IMAGES
src = sys.argv[1]; out = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img')
tot = 0
for key, (n, alt) in IMAGES.items():
    im = Image.open(os.path.join(src, f'{n:02d}.jpg')).convert('RGB')
    w, h = im.size
    # house-style crop: trim ~6% and nudge toward the upper-left third, light warm grade
    cw, ch = int(w * .94), int(h * .94)
    x0, y0 = int((w - cw) * .4), int((h - ch) * .35)
    im = im.crop((x0, y0, x0 + cw, y0 + ch))
    im = ImageEnhance.Color(im).enhance(1.04)
    for size, suffix, q in ((1600, '', 76), (800, '-800', 72)):
        c = im.copy(); c.thumbnail((size, size * 2), Image.LANCZOS)
        p = os.path.join(out, f'menomonee-falls-{key}{suffix}.webp'); c.save(p, 'WEBP', quality=q, method=5)
        tot += os.path.getsize(p)
print(len(IMAGES), 'images', tot // 1024, 'KB')
