import json,subprocess as sp,glob,os
G=json.load(open('groups.json'));os.makedirs('grp',exist_ok=True)
S=json.loads(sp.check_output(['node','-e',"console.log(JSON.stringify(require('./steps.cjs').map(s=>s.d)))"]))
for i,g in enumerate(G):
    f=sorted(glob.glob(f'seg3/{i:02d}_*.mp4'));open(f'grp/{i}.txt','w').write(''.join(f"file '../{x}'\n" for x in f))
    sp.check_call(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'grp/{i}.txt','-c','copy',f'grp/{i:02d}.mp4'])
    n=int(sp.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'grp/{i:02d}.mp4']).decode().strip().strip(','))
    want=round((g['D']+(.4 if i<len(G)-1 else 0))*24);assert abs(n-want)<=0,(i,n,want)
for i in range(len(S)):sp.check_call(['convert',f'cap/{i:02d}.png','-crop','1920x110+0+940','+repage',f'cap/c{i:02d}.png'])
open('cap/l.txt','w').write('ffconcat version 1.0\n'+''.join(f"file 'c{i:02d}.png'\nduration {d}\n" for i,d in enumerate(S))+f"file 'c{len(S)-1:02d}.png'\n")
sp.check_call('ffmpeg -y -v error -f concat -i cap/l.txt -vf fps=24,format=rgba -c:v qtrle cap/cap.mov',shell=True)
c=['ffmpeg','-y','-v','error'];fc='';off=0;p='[0:v]'
for i in range(len(G)):c+=['-i',f'grp/{i:02d}.mp4']
for i in range(1,len(G)):off+=G[i-1]['D'];fc+=f'{p}[{i}:v]xfade=transition=fade:duration=0.4:offset={off}[x{i}];';p=f'[x{i}]'
c+=['-i','cap/cap.mov'];T=sum(S)
fc+=f'{p}[{len(G)}:v]overlay=0:940:eof_action=repeat,fade=t=out:st={T-.8}:d=0.8,format=yuv420p[v]'
sp.check_call(c+['-filter_complex',fc,'-map','[v]','-t',str(T),'-r','24','-c:v','libx264','-preset','medium','-crf','22','-maxrate','6M','-bufsize','12M','-movflags','+faststart','Scattering_of_Light_Waves_3D_Film.mp4'])
print(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration,size:stream=width,height','-of','default=nw=1','Scattering_of_Light_Waves_3D_Film.mp4']).decode())
