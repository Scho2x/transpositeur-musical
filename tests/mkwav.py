import struct, math, random
sr = 44100
def make(path, midis, bpm, secs=40):
    n = sr * secs
    freqs = [440 * 2 ** ((m - 69) / 12) for m in midis]
    beat = 60 / bpm
    out = bytearray()
    rnd = random.Random(1)
    for i in range(n):
        t = i / sr
        v = sum(math.sin(2 * math.pi * f * t) for f in freqs) * 0.12
        tb = t % beat
        if tb < 0.12:
            env = math.exp(-tb * 30)
            v += 0.6 * env * math.sin(2 * math.pi * (50 + 80 * math.exp(-tb * 40)) * tb)
        tb2 = (t + beat / 2) % beat
        if tb2 < 0.03:
            v += 0.15 * math.exp(-tb2 * 150) * (rnd.random() * 2 - 1)
        s = max(-32767, min(32767, int(v * 32767 * 0.7)))
        out += struct.pack('<hh', s, s)
    with open(path, 'wb') as f:
        f.write(b'RIFF' + struct.pack('<I', 36 + len(out)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 2, sr, sr * 4, 4, 16) + b'data' + struct.pack('<I', len(out)) + bytes(out))

make('/tmp/a_Am_128.wav', [57, 60, 64, 69, 45, 76], 128)      # 8A
make('/tmp/b_Bbm_125.wav', [58, 61, 65, 70, 46, 77], 125)     # 3A
make('/tmp/c_Am_90.wav', [57, 60, 64, 69, 45], 90)            # 8A, tempo far
print('ok')
