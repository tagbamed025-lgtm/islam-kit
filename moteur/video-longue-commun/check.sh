# usage: check.sh  (dans le dossier vidéo) : timeline + html + planche contact
cp ../engine/*.py ../engine/*.sh . ; python3 align.py > align.txt; grep '!!' align.txt
python3 core_timeline.py > tl.txt || exit 1
cat tl.txt; python3 build_html.py; python3 - <<'P'
import json;D=json.load(open('data.json'))
S=D['shots'];T=[]
for i,(a,b) in enumerate(zip(S,S[1:]+[{'t':D['DUR']}])):
    d=b['t']-a['t'];T.append(round(a['t']+max(.6,d*.7),2))
    if d<1 or d>7.6: print('PLAN',i,a['img'],round(a['t'],1),'durée',round(d,1))
W=[(w[0],w[1],c['hide']) for c in D['chunks'] for l in c['lines'] for w in [l[-1]]]
sh=[x for x in W if x[2]-x[1]<.12];print('courts',sh[:8])
B=[(w[0],round(w[1],1),round(w[2]-w[1],2)) for c in D['chunks'] for l in c['lines'] for w in l if (w[2]-w[1])<.018*len(w[0])];print('mots trop brefs',B)
open('ts.txt','w').write(','.join(map(str,T)))
P
[ "$1" = q ] && exit; rm -f snaps/*; python3 snap.py $(cat ts.txt) && montage snaps/*.jpg -resize 400x -tile 7x -geometry +3+3 -quality 85 planche.jpg
