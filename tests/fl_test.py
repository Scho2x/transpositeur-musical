"""Test navigateur du bloc « Préparation FL Studio » (lancer mkwav.py avant)."""
import asyncio, struct, math, random, zipfile, os
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
sr = 44100

def wav(path, samples):
    data = b''.join(struct.pack('<h', max(-32767, min(32767, int(s * 32767)))) for s in samples)
    with open(path, 'wb') as f:
        f.write(b'RIFF' + struct.pack('<I', 36 + len(data)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, sr, sr * 2, 2, 16) + b'data' + struct.pack('<I', len(data)) + data)

# one-shot de kick (0,4 s) et boucle de batterie seule à 124 BPM
wav('/tmp/kick_oneshot.wav', [0.8 * math.exp(-i / sr * 25) * math.sin(2 * math.pi * (50 + 120 * math.exp(-i / sr * 40)) * i / sr) for i in range(int(sr * 0.4))])
rnd = random.Random(2)
beat = 60 / 124
wav('/tmp/drums_124.wav', [(0.7 * math.exp(-((i / sr) % beat) * 30) * math.sin(2 * math.pi * 55 * ((i / sr) % beat))) + (0.2 * math.exp(-(((i / sr) + beat / 2) % beat) * 120) * (rnd.random() * 2 - 1)) for i in range(sr * 16)])

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={'width': 1000, 'height': 1200}, accept_downloads=True)
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto((ROOT / 'index.html').as_uri())
        await pg.select_option('#flKey', '9m')   # La mineur
        await pg.fill('#flBpm', '124')
        await pg.set_input_files('#flFiles', ['/tmp/a_Am_128.wav', '/tmp/b_Bbm_125.wav', '/tmp/c_Am_90.wav', '/tmp/kick_oneshot.wav', '/tmp/drums_124.wav'])
        await pg.wait_for_function("document.getElementById('flStatus').textContent.includes('analysé')", timeout=120000)
        print(await pg.inner_text('#flTab'))
        await pg.select_option('#flSort', 'verdict')
        await pg.locator('#flCard').screenshot(path='/tmp/fl.png')
        async with pg.expect_download() as d:
            await pg.click('#flCsv')
        csv = await (await d.value).path()
        print(open(csv, encoding='utf-8-sig').read())
        async with pg.expect_download() as d:
            await pg.click('#flZip')
        z = await (await d.value).path()
        with zipfile.ZipFile(z) as zf:
            print('zip test:', zf.testzip(), zf.namelist())
        await pg.set_viewport_size({'width': 380, 'height': 900})
        await pg.locator('#flCard').screenshot(path='/tmp/fl_m.png')
        print('errors', errs)
        await br.close()

asyncio.run(main())
