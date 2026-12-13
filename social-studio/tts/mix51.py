# W51 mixes: frames + groove + SFX + voiceover -> social-media/<slug>/video.mp4 (run from repo root)
import subprocess
V = 'social-studio/video'; VO = 'social-studio/tts/vo'; DUR = 24.0
AT = [0.4, 4.0, 9.4, 13.5, 17.8]
JOBS = [
 ('s30', 'social-media/w51-mon-pov-kings', 'afro24.wav', 'sfx_n30.wav', 'k'),
 ('s31', 'social-media/w51-wed-why-becca', 'lofi24.wav', 'sfx_n31.wav', 'b'),
 ('s32', 'social-media/w51-fri-nobody-brainy', 'afro24.wav', 'sfx_n32.wav', 'r'),
 ('s33', 'social-media/w51-sun-ifyou-royalhome', 'lofi24.wav', 'sfx_n33.wav', 'h'),
]
import os
for fr, out, music, sfx, p in JOBS:
    os.makedirs(out, exist_ok=True)
    lines = [(f'{p}{i+1}', t) for i, t in enumerate(AT)]
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-framerate', '30', '-i', f'{V}/{fr}-frames-v/%05d.png', '-i', f'{V}/{music}', '-i', f'{V}/{sfx}']
    for k, _ in lines: cmd += ['-i', f'{VO}/{k}.wav']
    fc = []; labels = ''
    for i, (k, t) in enumerate(lines):
        fc.append(f'[{i+3}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(t*1000)}|{int(t*1000)},volume=1.3[v{i}]'); labels += f'[v{i}]'
    fc.append(f'{labels}amix=inputs={len(lines)}:duration=longest:normalize=0[vo]')
    fc.append(f'[1:a]volume=0.28,afade=t=out:st={DUR-1.5}:d=1.5[m]')
    fc.append('[2:a]volume=0.4[s]')
    fc.append(f'[m][s][vo]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.89,volume=0.88,atrim=0:{DUR}[a]')
    cmd += ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', str(DUR), f'{out}/video.mp4']
    r = subprocess.run(cmd, capture_output=True, text=True); print(out, 'ok' if r.returncode == 0 else r.stderr[-400:])
