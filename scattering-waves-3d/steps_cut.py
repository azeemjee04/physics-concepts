import json,subprocess as sp,glob,os,re
from concurrent.futures import ThreadPoolExecutor as E
G=json.load(open('groups.json'));S=json.loads(sp.check_output(['node','-e',"console.log(JSON.stringify(require('./steps.cjs')))"]))
os.makedirs('grp',exist_ok=True);os.makedirs('Steps',exist_ok=True)
done=set(re.findall(r'done (\S+)',open('seg3/log.txt').read()));jobs=[l.split()[0] for l in open('jobs4.txt')]
i=0;J=[]
for g,q in enumerate(G):
    need=[j for j in jobs if j.startswith(f'seg3/{g:02d}_')];ok=all(j in done for j in need);t=0;first=1
    while t<q['D']:
        s=S[i]
        if ok:
            if first:
                open(f'grp/{g}.txt','w').write(''.join(f"file '../{x}'\n" for x in sorted(need)));sp.check_call(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'grp/{g}.txt','-c','copy',f'grp/{g:02d}.mp4']);first=0
            nm=re.sub(r'[^A-Za-z0-9]+','_',s['ti'].split('(')[0] or ['Sky_blue','Clouds_white','Clouds_dark','Sun_reddish'][i-39]+'_answer').strip('_')
            J.append((i,g,t,s['d'],f'Steps/Step_{i+1:02d}_{nm}.mp4'))
        t+=s['d'];i+=1
def cut(a):
    i,g,t,d,o=a
    if os.path.exists(o):return
    sp.check_call(['convert',f'cap/{i:02d}.png','-crop','1920x110+0+940','+repage',f'cap/c{i:02d}.png'])
    sp.check_call(['ffmpeg','-y','-v','error','-i',f'grp/{g:02d}.mp4','-i',f'cap/c{i:02d}.png','-filter_complex',f'[0:v]trim=start_frame={t*24}:end_frame={(t+d)*24},setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:940,format=yuv420p','-r','24','-an','-c:v','libx264','-preset','veryfast','-crf','20','-movflags','+faststart',o+'.part.mp4']);os.rename(o+'.part.mp4',o)
    n=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o]));assert abs(n-d)<.06,(o,n,d)
with E(4) as e:list(e.map(cut,J))
print(len(J),'steps ready');print('\n'.join(os.listdir('Steps') and sorted(os.listdir('Steps'))))
