#!/usr/bin/env python3
"""將 art-raw/ 嘅 AI 原圖變成遊戲用嘅圖，放入 art/。
  bg-<名>.png            → art/bg-<名>.webp（背景，裁成 16:9、闊 2048）
  people-a / people-b / objects.png → 逐格裁開、去 #FF00FF 底 → art/<物件>.webp
用法：python3 tools/process_art.py [art-raw 資料夾] [art 資料夾]　需要 pillow、numpy。"""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent
raw = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else R / 'art-raw'
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else R / 'art'; out.mkdir(exist_ok=True)
sheets = json.loads((R / 'tools/cells.json').read_text(encoding='utf8'))
fix = json.loads((R / 'tools/touchups.json').read_text(encoding='utf8'))
def touch(g, spots):
    a = np.asarray(g).astype(float).copy(); h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]
    for x, y, rx, ry in spots:
        d = np.sqrt(((xx - x * w) / (rx * w)) ** 2 + ((yy - y * h) / (ry * h)) ** 2); ring = (d > 1) & (d < 2.4) & (a[..., 0] > 205) & (a[..., 0] - a[..., 2] > 45) & (a[..., 1] > 140)
        top, low = ring & (yy < y * h), ring & (yy >= y * h)      # 上下皮膚色深淺唔同，由上至下漸變
        ct, cl = (np.median(a[r][:, :3], 0) for r in (top, low)); f = np.clip((yy - (y - ry) * h) / (2 * ry * h), 0, 1)[..., None]
        k = np.clip((1.25 - d) / .3, 0, 1)[..., None]; a[..., :3] = a[..., :3] * (1 - k) + (ct * (1 - f) + cl * f) * k
    return Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA')
def cover(im, asp=16 / 9):
    w, h = im.size
    if abs(w / h - asp) > .06: print(f'  ⚠ 比例 {w}x{h} 唔係 16:9，會裁走邊位')
    nw, nh = (round(h * asp), h) if w / h > asp else (w, round(w / asp))
    return im.crop(((w - nw) // 2, (h - nh) // 2, (w - nw) // 2 + nw, (h - nh) // 2 + nh))
def key(im):
    if im.width < 2600: im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)      # 先放大再去底，邊位順好多
    a = np.asarray(im.convert('RGB')).astype(float)
    edge = np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3)]); k = np.median(edge, 0)      # AI 嘅洋紅未必啱啱 FF00FF
    if min(k[0], k[2]) - k[1] < 120: print('  ⚠ 底色唔似洋紅', k)
    full = min(k[0], k[2]) - k[1]; m = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]
    al = 1 - np.clip((m - full * .22) / (full * .6), 0, 1)
    c = np.where(al[..., None] > .02, (a - (1 - al[..., None]) * k) / np.maximum(al[..., None], .02), 0)
    spill = np.maximum(np.minimum(c[..., 0], c[..., 2]) - c[..., 1] - 25, 0) * (al < .98); c[..., 0] -= spill; c[..., 2] -= spill
    near = np.asarray(Image.fromarray(((al < .6) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(9))) > 0      # 貼邊幾個像素：抽走線條上嘅紫影
    ex = np.maximum(np.minimum(c[..., 0], c[..., 2]) - c[..., 1] - 2, 0) * near; c[..., 0] -= ex; c[..., 2] -= ex
    ex = np.maximum(np.minimum(c[..., 0], c[..., 2]) - c[..., 1] - 12, 0); c[..., 0] -= ex; c[..., 2] -= ex      # 手臂同身之間嘅窄罅
    return Image.fromarray(np.dstack([np.clip(c, 0, 255), al * 255]).astype('uint8'), 'RGBA')
for f in sorted(raw.glob('*.png')) + sorted(raw.glob('*.jpg')) + sorted(raw.glob('*.webp')):
    im = cover(Image.open(f).convert('RGB')); n = f.stem
    if n.startswith('bg-'):
        a = np.asarray(im.resize((2048, 1152), Image.LANCZOS)).copy(); a[-7:] = a[-8]      # 參考圖最底有條幼線，AI 會照抄，抹走佢
        row = a[:7].mean(0)[::4]      # 天空延伸用：抹走紙紋直線，但保留樓宇邊位（中位數濾波）
        for _ in range(4): row = np.median(np.stack([np.roll(np.pad(row, ((20, 20), (0, 0)), 'edge'), s, 0)[20:-20] for s in range(-14, 15)]), 0)
        for _ in range(3): row = np.stack([np.pad(row, ((1, 1), (0, 0)), 'edge')[s:s + len(row)] for s in range(3)]).mean(0)
        Image.fromarray(np.repeat(row[None], 4, 0).clip(0, 255).astype('uint8')).save(out / f'top-{n[3:]}.webp', lossless=True)
        Image.fromarray(a).save(out / f'{n}.webp', quality=82, method=6); print(n, '→ 背景')
    elif n in sheets:
        s = sheets[n]; k = key(im); W, H = k.size; cw, ch = W / s['cols'], H / s['rows']
        for i, c in enumerate(s['cells']):
            x, y = i % s['cols'], i // s['cols']; g = k.crop((round(x * cw), round(y * ch), round(x * cw + cw), round(y * ch + ch)))
            al = np.asarray(g)[..., 3]; edge = max((al[:, :3] > 60).mean(), (al[:, -3:] > 60).mean(), (al[:3] > 60).mean(), (al[-3:] > 60).mean()); fill = (al > 60).mean()
            if edge > .01: print(f"  ⚠ {c['k']} 掂到格邊，可能過咗界")
            if fill < .02: print(f"  ⚠ {c['k']} 差唔多係空格")
            if g.height > 760: g = g.resize((round(g.width * 760 / g.height), 760), Image.LANCZOS)
            if c['k'] in fix: g = touch(g, fix[c['k']])
            g.save(out / f"{c['k']}.webp", quality=88, method=6)
        print(n, '→', len(s['cells']), '件')
    else: print('略過（檔名唔啱）', f.name)
for s in fix.get('貼圖', []):      # 由一件物品抄一忽貼去另一件
    if not ((out / f"{s['from']}.webp").exists() and (out / f"{s['to']}.webp").exists()): continue
    a, b = Image.open(out / f"{s['from']}.webp").convert('RGBA'), Image.open(out / f"{s['to']}.webp").convert('RGBA')
    x0, y0, x1, y1 = (round(v * (a.width, a.height)[i % 2]) for i, v in enumerate(s['box'])); q = a.crop((x0, y0, x1, y1)); w, h = q.size
    yy, xx = np.mgrid[:h, :w]; r = h * .36; dx = np.maximum(np.abs(xx - w / 2) - (w / 2 - r - 6), 0); d = np.hypot(dx, yy - h / 2)
    q.putalpha(Image.fromarray((np.clip((r - d) / 5, 0, 1) * 255).astype('uint8'))); q = q.rotate(s['rot'], Image.BICUBIC, expand=True)
    b.alpha_composite(q, (round(s['at'][0] * b.width - q.width / 2), round(s['at'][1] * b.height - q.height / 2))); b.save(out / f"{s['to']}.webp", quality=88, method=6); print('貼圖', s['from'], '→', s['to'])
