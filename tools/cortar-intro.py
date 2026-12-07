#!/usr/bin/env python3
"""Corta o trecho com mais movimento de um vídeo e salva em assets/intro/<nome>.mp4 (sem áudio).

Uso: python3 tools/cortar-intro.py caminho/do/video.mp4 nome [duracao_em_segundos]
Ex.:  python3 tools/cortar-intro.py ~/Downloads/bolha.mp4 bolha 0.7
Nomes: adesivos marinho bolha ransom azul foto terroso script
"""
import subprocess, sys, os
if len(sys.argv) < 3:
    sys.exit(__doc__)
src, nome = sys.argv[1], sys.argv[2]
dur = float(sys.argv[3]) if len(sys.argv) > 3 else 0.7
FPS, W, H = 24, 64, 36
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={FPS},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
fs = W * H
frames = [raw[i:i + fs] for i in range(0, len(raw) - fs + 1, fs)]
diffs = [0] + [sum(abs(a - b) for a, b in zip(frames[i], frames[i - 1])) for i in range(1, len(frames))]
n = max(2, round(dur * FPS))
margem = round(0.2 * FPS) if len(frames) > n + 2 * round(0.2 * FPS) else 0
best, start = -1, margem
for s in range(margem, len(frames) - n - margem + 1):
    v = sum(diffs[s + 1:s + n])
    if v > best:
        best, start = v, s
t0 = start / FPS
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'intro', nome + '.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-i', src, '-t', f'{n / FPS:.3f}', '-an', '-vf', 'scale=1280:-2', '-c:v', 'libx264', '-crf', '27', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
print(f'ok: {out}  (trecho de {t0:.2f}s a {t0 + n / FPS:.2f}s)')
