"""Overlay captions + mix voice and music. python3 finish.py <workdir> <out_music.mp4> <out_voice_only.mp4>"""
import sys, json, subprocess
W, OUT, OUT2 = sys.argv[1:4]
caps = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'caps.json')))
END = 79.58; CY = 1430
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', f'{W}/joined.mp4', '-i', f'{W}/real/vo.wav', '-i', f'{W}/real/music.mp3']
fc = []; cur = '0:v'
for i, (a, b) in enumerate(caps):
    cmd += ['-loop', '1', '-framerate', '30', '-t', f'{b + 0.3:.2f}', '-i', f'{W}/layers/cap{i:02d}.png']
    n = i + 3
    fc.append(f"[{n}:v]format=rgba,fade=in:st={a:.2f}:d=0.2:alpha=1,fade=out:st={b - 0.16:.2f}:d=0.16:alpha=1[c{i}]")
    fc.append(f"[{cur}][c{i}]overlay=x=(W-w)/2:y={CY}-h/2+14*(1-min(1\\,max(0\\,(t-{a:.2f})/0.28))):eval=frame:eof_action=pass:enable='between(t,{a - 0.02:.2f},{b + 0.02:.2f})'[v{i}]")
    cur = f'v{i}'
fc.append(f"[{cur}]format=yuv420p[vout]")
fc.append(f"[1:a]aresample=48000,loudnorm=I=-15:TP=-1.5:LRA=11,apad,atrim=0:{END},asplit=3[vo][vsc][vo2]")
fc.append(f"[2:a]aresample=48000,atrim=0:{END},loudnorm=I=-14:TP=-2,volume=-11dB,afade=in:d=1.2,afade=out:st={END - 1.9:.2f}:d=1.9[mu]")
fc.append("[mu][vsc]sidechaincompress=threshold=0.025:ratio=5:attack=25:release=450:makeup=1[duck]")
fc.append("[vo][duck]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9:level=false[aout]")
fc.append("[vo2]alimiter=limit=0.9:level=false[aout2]")
cmd += ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]', '-t', str(END),
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', '30', '-threads', '3',
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT,
        '-map', '0:v', '-map', '[aout2]', '-t', str(END), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT2 + '.noCaps.mp4']
subprocess.run(cmd, check=True)
# voice-only version keeps the captions: copy video from OUT, swap audio
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT, '-i', OUT2 + '.noCaps.mp4', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', OUT2], check=True)
