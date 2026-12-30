#!/usr/bin/env python3
"""驗收用：將 AI 圖同參考圖疊埋，輸出 check/<名>.png，並計結構位置似唔似。"""
import pathlib, sys
import numpy as np
from PIL import Image, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent; raw = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else R / 'art-raw'
out = R / 'check'; out.mkdir(exist_ok=True)
ed = lambda im: np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(2)).filter(ImageFilter.FIND_EDGES)).astype(float)
for f in sorted(p for p in raw.iterdir() if p.suffix in ('.png', '.jpg', '.webp')):
    ref = R / 'refs' / f'{f.stem}.png'
    if not ref.exists(): continue
    a, b = Image.open(ref).convert('RGB').resize((1280, 720)), Image.open(f).convert('RGB'); o = b.size; b = b.resize((1280, 720)); e = ed(a); e[:4] = e[-4:] = 0; e[:, :4] = e[:, -4:] = 0; g = ed(b); best = None
    for dy in range(-12, 13, 3):
        for dx in range(-12, 13, 3):
            v = np.corrcoef(e.ravel(), np.roll(g, (dy, dx), (0, 1)).ravel())[0, 1]; best = max(best or (v, dx, dy), (v, dx, dy))
    ov = np.asarray(b).copy(); ov[e > 40] = [255, 0, 0] if 'bg' in f.stem else [0, 0, 0]; Image.fromarray(ov).save(out / f'{f.stem}.png')
    print(f'{f.name}  原圖 {o[0]}x{o[1]}  輪廓相似 {best[0]:.2f}  最佳偏移 ({best[1]},{best[2]})/1280')
