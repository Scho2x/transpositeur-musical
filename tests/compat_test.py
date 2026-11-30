import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

async def run(pg, a, b):
    await pg.set_input_files('#fileA', a)
    await pg.set_input_files('#fileB', b)
    await pg.wait_for_function("document.querySelector('#verdict .badge')", timeout=60000)
    print('A:', await pg.text_content('#slotA .slotB'), '| B:', await pg.text_content('#slotB .slotB'))
    print(await pg.inner_text('#verdict'))
    print('---')

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={'width': 900, 'height': 1000})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto((Path(__file__).resolve().parent.parent/'index.html').as_uri())
        await run(pg, '/tmp/a_Am_128.wav', '/tmp/b_Bbm_125.wav')
        await pg.locator('#compatCard').screenshot(path='/tmp/compat.png')
        await pg.click('#sendB')
        await pg.wait_for_function("document.getElementById('status').textContent.startsWith('Morceau 2')", timeout=30000)
        print('main:', await pg.text_content('#status'), await pg.text_content('#kSemi'))
        await pg.goto((Path(__file__).resolve().parent.parent/'index.html').as_uri())
        await run(pg, '/tmp/a_Am_128.wav', '/tmp/c_Am_90.wav')
        print('errors', errs)
        await br.close()
asyncio.run(main())
