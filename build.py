"""Assemble index.html (un seul fichier, hors ligne) à partir de src/template.html + vendor/lame.min.js."""
import re
from pathlib import Path

root = Path(__file__).parent
t = (root / 'src/template.html').read_text(encoding='utf-8')
lame = (root / 'vendor/lame.min.js').read_text(encoding='utf-8')
assert '</script' not in lame.lower()
out = t.replace('/*LAMEJS*/', lame)
(root / 'index.html').write_text(out, encoding='utf-8')

# Copie du code du worker pour les tests Node
w = re.search(r'<script type="text/plain" id="workerSrc">(.*?)</script>', out, re.S).group(1)
(root / 'tests/worker_test_copy.js').write_text(
    'global.postMessage=()=>{};\n' + w + '\nmodule.exports={pitchShift,detectKey,detectBpm,encMp3,encWav};\n',
    encoding='utf-8')
print('index.html :', len(out), 'octets')
