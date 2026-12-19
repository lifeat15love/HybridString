import json, subprocess
tl=json.load(open('timeline.json')); total=tl[-1]['start']+tl[-1]['dur']
args=['ffmpeg','-v','error','-y']
for x in tl: args+=['-i',f"audio/fast/{x['id']}.wav"]
f=[f"[{i}:a]aresample=48000,aformat=channel_layouts=mono,adelay={int(x['vo_at']*1000)}[v{i}]" for i,x in enumerate(tl)]
f.append("".join(f"[v{i}]" for i in range(len(tl)))+f"amix=inputs={len(tl)}:normalize=0,apad,atrim=0:{total:.3f}[vo]")
subprocess.run(args+['-filter_complex',';'.join(f),'-map','[vo]','-ac','1','-ar','48000','audio/vo_full.wav'],check=True)
mix=(f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{total:.3f},volume=0.30,afade=t=in:d=0.6,afade=t=out:st={total-2.5:.3f}:d=2.5[m];"
     "[0:a]aformat=channel_layouts=stereo,asplit=2[vo1][vo2];[m][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[md];"
     "[vo2][md]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[out]")
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/vo_full.wav','-stream_loop','5','-i','audio/life.mp3','-filter_complex',mix,'-map','[out]','-ar','48000','-c:a','pcm_s16le','audio/mix.wav'],check=True)
print('mix',total)
