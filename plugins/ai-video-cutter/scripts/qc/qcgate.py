# qcgate.py <tag> [G2]  -> <workdir>/<tag>/<G>/qc.json  (PASS/WARN/FAIL)
# Voraussetzung: meta.json (nw=Wortliste Endschnitt, MAP=Schnittabbildung, words=Quellwoerter, QC, cards, NEWT), cfg.json, final.mp4, fin.log
import json,sys,re,subprocess,numpy as np,cv2,os
TAG=sys.argv[1]; G=sys.argv[2] if len(sys.argv)>2 else 'G2'; D=os.environ.get('GENDIR','/tmp/qc/gen')+f'/{TAG}/{G}'
CASC=os.environ.get('CASCADES',getattr(getattr(cv2,'data',None),'haarcascades','')) 
M=json.load(open(D+'/meta.json')); cfg=json.load(open(D+'/cfg.json')); fails=[];warns=[];info=[]
NW=M['nw']; NEWT=M['NEWT']; SR=16000
raw=subprocess.run(['ffmpeg','-v','error','-i',D+'/final.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.float32)
def rms(a,b):
    x=A[int(max(0,a)*SR):int(b*SR)]; return 20*np.log10(np.sqrt((x**2).mean())+1e-9) if len(x) else -99
if NW:
    last=NW[-1]
    if not re.search(r'[.?!]$',last[2]): fails.append('Reel endet ohne Satzende: "%s"'%last[2])
    tail=NEWT-last[1]
    if tail>0.8: warns.append('Ausklang %.2fs'%tail)
    info.append('Letzte Woerter: '+' '.join(w[2] for w in NW[-8:]))
    info.append('Erste Woerter: '+' '.join(w[2] for w in NW[:8]))
for e in M['QC'].get('edge',[]):
    (warns if e.startswith('WARN') else info).append(e)
W=M['words']; cuts=[]
for a,b,c in M['MAP']:
    for t in (a,b):
        for ws,we,w in W:
            if ws+0.04<t<we-0.04: fails.append('Schnitt im Wort "%s" bei Quelle %.2fs'%(w,t))
    if c>0.1: cuts.append(c)
for c in sorted(set(round(x,3) for x in cuts)):
    pre,post=rms(c-0.12,c-0.02),rms(c+0.02,c+0.12)
    if min(pre,post)>-32 and abs(pre-post)>10: warns.append('Pegelsprung %.1f dB bei %.2fs'%(post-pre,c))
    gap=rms(c-0.04,c+0.04)
    if gap<-65 and max(pre,post)>-35: fails.append('Aussetzer am Schnitt %.2fs'%c)
    x=A[int(c*SR)-3:int(c*SR)+3]
    if len(x)>5 and np.abs(np.diff(x)).max()>0.5: warns.append('Knackser %.2fs'%c)
if M['QC'].get('hook_dropped'): info.append('Hook-Dopplung entfernt')
for c in M['cards']:
    if c['t1']-c['t0']<1.0: fails.append('Karte kuerzer 1s (Aufblitzer) %.2f'%c['t0'])
fc=cv2.CascadeClassifier(CASC+'haarcascade_frontalface_default.xml'); fp=cv2.CascadeClassifier(CASC+'haarcascade_profileface.xml')
for sg in cfg['segments']:
    if sg[0]!='A' or sg[2]-sg[1]<2.5: continue
    hit=0
    for q in (0.25,0.5,0.75):
        t=sg[1]+(sg[2]-sg[1])*q
        subprocess.run(['ffmpeg','-y','-v','error','-ss','%.3f'%t,'-i',D+'/final.mp4','-frames:v','1','-vf','scale=540:-2',D+'/_f.jpg'])
        im=cv2.imread(D+'/_f.jpg')
        if im is None: continue
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
        if len(fc.detectMultiScale(g,1.1,4,minSize=(40,40)))+len(fp.detectMultiScale(g,1.1,4,minSize=(40,40)))>0: hit+=1
    if hit==0: warns.append('Keine Person erkannt in Phone-Segment %.1f-%.1fs'%(sg[1],sg[2]))
try: os.remove(D+'/_f.jpg')
except: pass
fl=open(D+'/fin.log').read(); I=re.findall(r'I:\s+(-?[\d.]+) LUFS',fl); P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',fl); v=re.findall(r'stream,video,([\d.]+)',fl); a=re.findall(r'stream,audio,([\d.]+)',fl); fz=re.findall(r'freeze=(\d+)',fl)
if not(I and abs(float(I[-1])+14.2)<0.7): fails.append('Loudness %s'%I[-1:])
if not(P and float(P[-1])<=-1.3): fails.append('Peak %s'%P[-1:])
if not(v and a and abs(float(v[-1])-float(a[-1]))<0.1): fails.append('A/V-Dauer')
if not(fz and fz[-1]=='0'): fails.append('Freeze')
res=dict(tag=TAG,verdict='FAIL' if fails else ('WARN' if warns else 'PASS'),fails=fails,warns=warns,info=info,dur=round(NEWT,1))
json.dump(res,open(D+'/qc.json','w'),ensure_ascii=False,indent=1); print(TAG,res['verdict'],len(fails),len(warns))
