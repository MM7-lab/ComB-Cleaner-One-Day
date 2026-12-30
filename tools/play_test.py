#!/usr/bin/env python3
"""六個畫面尺寸由頭玩到尾，截圖去 check/，報告邊頁要捲、有冇出錯。
用法：python3 tools/play_test.py [index.html 路徑]　需要 playwright。"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parent.parent; U = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else R / 'index.html').resolve().as_uri(); out = R / 'check'; out.mkdir(exist_ok=True)
async def play(b, name, size, ch, hab):
    pg = await b.new_page(viewport={'width': size[0], 'height': size[1]}); err = []; over = []
    pg.on('console', lambda m: err.append(m.text)); pg.on('pageerror', lambda e: err.append(str(e))); await pg.goto(U); await pg.wait_for_timeout(500)
    async def s(k):
        await pg.wait_for_timeout(900); r = await pg.evaluate("()=>{const p=document.getElementById('panel');return [p.scrollHeight-p.clientHeight,document.documentElement.scrollWidth-innerWidth]}")
        if r[0] > 1 or r[1] > 0: over.append((k, r))
        await pg.screenshot(path=str(out / f'{name}-{k}.png'))
    await s('0intro'); await pg.click('#x')
    for n, c in enumerate(ch, 1):
        await s(f'{n}a'); await pg.click(f'[data-k={c}]'); await s(f'{n}b-{c}'); await pg.click('#x'); j = 0
        while True:
            q = await pg.query_selector('button[data-g]')
            await s(f'{n}c{j}'); j += 1
            if q: await pg.click('button[data-g="2"]'); continue
            if await pg.query_selector('[data-k]') or await pg.query_selector('[data-h]'): break
            await pg.click('#x')
    m1 = await pg.evaluate("[np.textContent,ns.textContent]")
    for h in hab: await pg.click(f'[data-h={h}]')
    await s('6pick'); await pg.click('#x'); await s('7after'); m2 = await pg.evaluate("[np.textContent,ns.textContent]")
    print(name, ch, m1, '→', hab, m2, await pg.inner_text('h1'), '| 要捲', over, '| 出錯', err)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        await asyncio.gather(*[play(b, *a) for a in [('tv', (1920, 1080), 'abaab', ['drain', 'soup']), ('notebook', (1366, 768), 'babba', ['bin', 'drain']), ('ipad', (1024, 768), 'aabaa', ['glass', 'heat']), ('phone', (390, 844), 'abaaa', ['soup', 'bin']), ('ipad-up', (768, 1024), 'bbabb', ['bin', 'drain']), ('small', (375, 667), 'ababa', ['glass', 'bin'])]]); await b.close()
asyncio.run(main())
