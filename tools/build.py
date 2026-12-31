#!/usr/bin/env python3
"""將 src/ 同 art/ 砌成一個 index.html。用法：python3 tools/build.py [輸出檔] [圖片資料夾]
只需要 Python 3，唔使裝嘢。art/ 入面有圖就用圖，冇就用 src/ 嘅 SVG 畫法。"""
import base64, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else R / 'index.html'
art = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else R / 'art'
rd = lambda f: (R / 'src' / f).read_text(encoding='utf8')
uri = lambda f: 'data:image/webp;base64,' + base64.b64encode(f.read_bytes()).decode()
cells = json.loads((R / 'tools' / 'cells.json').read_text(encoding='utf8'))
box = {c['k']: c['box'] for s in cells.values() for c in s['cells']}
bg = {f.stem[3:]: f for f in sorted(art.glob('bg-*.webp'))}
top = {f.stem[4:]: f for f in sorted(art.glob('top-*.webp'))}
kd = {f.stem[5:]: f for f in sorted(art.glob('kind-*.webp'))}
ph = {f.stem[6:]: f for f in sorted(art.glob('photo-*.webp'))}
sp = {f.stem: f for f in sorted(art.glob('*.webp')) if f.stem in box}
obj = lambda d: ','.join(f"'{k}':'{uri(f)}'" for k, f in d.items())
t = rd('page.html').replace('/*RULES*/', rd('rules.js').strip()).replace('/*ART*/', rd('scene-art.js'))
css = rd('fonts.css')
have = set()
for a, b in re.findall(r'U\+([0-9a-fA-F]+)(?:-([0-9a-fA-F]+))?', css): have.update(range(int(a, 16), int(b or a, 16) + 1))
miss = sorted({c for c in re.sub(r'//.*|/\*.*?\*/|base64,[^)]*', '', t) if ord(c) > 0x2E7F and ord(c) not in have})
if miss: print('⚠ 字型缺字（要由 Claude 重新出字型）：', ''.join(miss))
t = t.replace('/*KIND*/', obj(kd)).replace('/*PHOTO*/', obj(ph)).replace('/*BG*/', obj(bg)).replace('/*TOP*/', obj(top)).replace('/*SP*/', obj(sp)).replace('/*BOX*/', ','.join(f"'{k}':{json.dumps(box[k])}" for k in sp)).replace('/*FONT*/', css)
out.write_text(t, encoding='utf8')
print(f'背景 {len(bg)}/6　人物同物件 {len(sp)}/{len(box)}　檔案 {out.stat().st_size/1e6:.1f} MB')
