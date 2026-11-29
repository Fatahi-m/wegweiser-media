# Splice Persian/Kurdish chunks + isolated German words (same vidIQ voice) into one narration.
# usage: python3 splice.py segments.json lang urls.json outdir
import json,sys,subprocess,os
seg=json.load(open(sys.argv[1])); lang=sys.argv[2]; U=json.load(open(sys.argv[3])); out=sys.argv[4]
os.makedirs(out,exist_ok=True)
B='https://assets.vidiq.com/voiceovers/4953c634-b882-4396-90e9-bea870534141/'
def get(key,uid):
    mp=f'{out}/{key}.mp3'; wv=f'{out}/{key}.wav'
    if not os.path.exists(wv):
        subprocess.run(['curl','-sS','-o',mp,B+uid+'.mp3'],check=True)
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',mp,'-af',
          'silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,aresample=44100',
          '-ac','1','-c:a','pcm_s16le',wv],check=True)
    return wv
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def sil(t):
    f=f'{out}/sil{int(t*1000)}.wav'
    if not os.path.exists(f): subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t',str(t),'-c:a','pcm_s16le',f],check=True)
    return f
files=[];starts=[];t=0;ci=0
for li,line in enumerate(seg[lang]):
    starts.append(round(t,3))
    for j,c in enumerate(line):
        if c.startswith('G:'): w=get('g_'+c[2:].replace(' ','_'),U['german'][c[2:]])
        else: w=get(f'c{ci:02d}',U[lang][ci]); ci+=1
        files.append(w); t+=dur(w)
        g=0.10 if j<len(line)-1 else 0.45
        files.append(sil(g)); t+=g
lst=f'{out}/list.txt'; open(lst,'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in files))
raw=f'{out}/raw.wav'
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',lst,'-c:a','pcm_s16le',raw],check=True)
json.dump({'starts':starts,'total':round(t,3)},open(f'{out}/timing.json','w'))
print(lang,'total',round(t,2),'starts',starts)
