import subprocess, sys, os
voice = sys.argv[1]; out = sys.argv[2]
OFF = 0.35; X = 0.4
chunks = [
 [(0.0,2.6,4.35),(2.6,6.8,4.15),(6.8,14.8,5.75),(14.8,19.7,5.9),(19.7,23.8,4.85),(23.8,26.5,3.15)],
 [(41.0,44.0,3.0)],
 [(27.3,32.6,3.6),(32.6,34.9,1.7),(34.9,37.6,2.4),(37.6,39.5,1.9)],
 [(44.0,50.55,6.2)],
]
os.makedirs('parts',exist_ok=True)
run=lambda c: subprocess.run(c,check=True)
lens=[]; n=0
for ci,ch in enumerate(chunks):
    files=[]; tot=0
    for k,(a,b,d) in enumerate(ch):
        sp=(b-a)/d
        if ci>0 and k==0: a-=X/2*sp; d+=X/2
        if ci<len(chunks)-1 and k==len(ch)-1: b+=X/2*sp; d+=X/2
        nf=round(d*30); f=f'parts/p{n}.mp4'; n+=1
        run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i','src/xmas.mp4','-map','0:v:0','-an',
             '-vf',f"setpts=(PTS-STARTPTS)*{d/(b-a):.5f},fps=30,scale=1080:1920,setsar=1,format=yuv420p",'-frames:v',str(nf),
             '-c:v','libx264','-preset','veryfast','-crf','12','-threads','2',f])
        files.append(f); tot+=nf/30
    open(f'parts/c{ci}.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in files))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'parts/c{ci}.txt','-c','copy',f'parts/c{ci}.mp4'])
    lens.append(tot)
fc=[]; cur='0:v'; L=lens[0]
for ci in range(1,len(chunks)):
    fc.append(f"[{cur}][{ci}:v]xfade=transition=fade:duration={X}:offset={L-X:.3f}[x{ci}]"); cur=f'x{ci}'; L+=lens[ci]-X
fc.append(f"[{cur}]fade=out:st={L-0.5:.3f}:d=0.5,format=yuv420p[v]")
fc.append(f"[{len(chunks)}:a]aresample=48000,highpass=f=70,loudnorm=I=-15:TP=-1.5:LRA=9,adelay={int(OFF*1000)}:all=1,apad=whole_dur={L:.3f},afade=out:st={L-0.4:.3f}:d=0.4[a]")
print('total',round(L,2))
cmd=['ffmpeg','-v','error','-y']
for ci in range(len(chunks)): cmd+=['-i',f'parts/c{ci}.mp4']
cmd+=['-i',voice,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',f'{L:.3f}','-c:v','libx264','-preset','medium','-crf','19','-threads','3',
      '-profile:v','high','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-ac','2','-movflags','+faststart',out]
run(cmd)
