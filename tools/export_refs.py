#!/usr/bin/env python3
"""由遊戲原本嘅 SVG 輸出參考圖去 refs/，同時寫 tools/cells.json（每格對應邊件物品）。
只有改咗 src/ 嘅畫法先要再行。需要 playwright。"""
import asyncio, json, pathlib, subprocess, sys, tempfile
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parent.parent
W, H = 2560, 1440
PEOPLE = {
  'people-a': ['ha-wave', 'ha-broom', 'ha-broom-sad', 'ha-carry-sad', 'ha-half', 'ha-hurt-sad', 'ha-tool', 'ha-wipe-sad'],
  'people-b': ['ha-sit', 'ha-lift-sad', 'ha-squat', 'ha-tired-sad', 'p-home', 'p-shop', 'p-walk', 'p-walk1'],
}
OBJ = {'sack1': 'sackV(1)', 'sack0': 'sackV(0)', 'glassbag': 'glassbagV', 'shard': 'shardV', 'cone': 'coneV', 'binbag': 'binbagV', 'bin': "binV('old')", 'cab': 'cabV',
       'chair': 'chairV', 'grate0': 'grateV(0)', 'grate1': 'grateV(1)', 't0': 'TRV[0]', 't1': 'TRV[1]', 't2': 'TRV[2]', 't3': 'TRV[3]', 't4': 'TRV[4]'}
def js(k):
    if k in OBJ: return OBJ[k]
    a = k.split('-')
    return f"haV('{a[1]}'{', \'sad\'' if a[-1] == 'sad' else ''})" if a[0] == 'ha' else f"pplV('{a[1].rstrip('1')}', {0 if a[1] == 'walk' else 1})"
HOOK = """
window.svgOf = s => s.replace(/<ellipse[^>]*opacity="\\.2\\d?"\\/>/g, '').replace(/ opacity="\\.85"/g, '');
window.bbox = s => { document.body.innerHTML = `<svg id="q" width="900" height="900" viewBox="-300 -300 600 600"><g id="g">${svgOf(s)}</g></svg>`; const b = document.getElementById('g').getBBox(); return [b.x, b.y, b.width, b.height]; };
window.sheet = (cells, c, r) => { document.body.innerHTML = `<style>*{animation:none!important}body{margin:0;background:#f0f}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440">${cells.map(([s, b], i) => `<svg x="${i % c * 2560 / c}" y="${(i / c | 0) * 1440 / r}" width="${2560 / c}" height="${1440 / r}" viewBox="${b.join(' ')}">${svgOf(s)}</svg>`).join('')}</svg>`; };
window.bgref = id => { const A = ACT[DAY.findIndex(d => d.id === id)], c = A ? A.cam : street; scene(c, '', { nobin: 1 }); const r = bgRect(c), s = $('scene'); s.setAttribute('viewBox', r.join(' ')); s.setAttribute('preserveAspectRatio', 'none'); s.querySelectorAll('text').forEach(x => x.remove()); document.body.innerHTML = ''; document.body.append(s); s.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh'; };
window.run_ = f => eval(f);
"""
async def main():
    empty = tempfile.mkdtemp(); tmp = pathlib.Path(empty) / 'i.html'
    subprocess.run([sys.executable, str(R / 'tools/build.py'), str(tmp), empty], check=True, stdout=subprocess.DEVNULL)
    t = tmp.read_text(encoding='utf8'); assert t.count('show();\n</script>') == 1
    tmp.write_text(t.replace('show();\n</script>', 'show();' + HOOK + '\n</script>'), encoding='utf8')
    cells = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': W, 'height': H})
        async def fresh(): await pg.goto(tmp.as_uri()); await pg.wait_for_timeout(200)
        for id in ['heat', 'street', 'soup', 'glass', 'bin', 'drain']:
            await fresh(); await pg.evaluate(f"bgref('{id}')"); await pg.wait_for_timeout(150); await pg.screenshot(path=str(R / f'refs/bg-{id}.png'))
        await fresh()
        for name, ks, c, r in [(n, k, 4, 2) for n, k in PEOPLE.items()] + [('objects', list(OBJ), 4, 4)]:
            asp = (W / c) / (H / r); rows = []
            for k in ks:
                if k in OBJ:
                    x, y, w, h = await pg.evaluate(f"bbox(run_({json.dumps(js(k))}))"); w2, h2 = w * 1.3 + 10, h * 1.3 + 10
                    w2, h2 = (h2 * asp, h2) if w2 / h2 < asp else (w2, w2 / asp)
                    box = [round(v, 2) for v in (x + w / 2 - w2 / 2, y + h / 2 - h2 / 2, w2, h2)]
                else: box = [-135, -270, 270, round(270 / asp, 2)]
                rows.append({'k': k, 'box': box})
            cells[name] = {'cols': c, 'rows': r, 'cells': rows}
            await pg.evaluate("([ks, c, r]) => sheet(ks.map(([f, b]) => [run_(f), b]), c, r)", [[[js(q['k']), q['box']] for q in rows], c, r])
            await pg.wait_for_timeout(150); await pg.screenshot(path=str(R / f'refs/{name}.png'))
        await b.close()
    (R / 'tools/cells.json').write_text(json.dumps(cells, ensure_ascii=False, indent=1), encoding='utf8'); print({k: len(v['cells']) for k, v in cells.items()})
asyncio.run(main())
