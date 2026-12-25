# usage : final.sh <dossier> -> out/<titre>.mp4 + 2 miniatures. Seul traitement du son : volume (−14 LUFS), aucun ajout.
E=$(cd "$(dirname "$0")" && pwd); W=$(cd "$1" && pwd); cd $W
I=$(ffmpeg -i rec.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
ffmpeg -v error -y -i rec.wav -af "volume=$(python3 -c "print(-14-($I))")dB,alimiter=limit=0.8:attack=5:release=80:level=disabled" -ar 48000 -c:a pcm_s16le mix.wav
python3 $E/render.py $W 0 2 & python3 $E/render.py $W 1 2 & wait
printf "file 'part0.mp4'\nfile 'part1.mp4'\n" > list.txt; mkdir -p out; rm -f out/*.mp4
T=$(python3 -c "
import json,re;D=json.load(open('data.json'));t=f\"{D['titre']} – Sourate {D['s']} {D['ref'].replace(':','.')}\";print(re.sub(r'\s+',' ',re.sub(r'[?:/\"*<>|]','',t)).strip())")
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "out/$T.mp4"
python3 $E/render.py $W thumb; echo "RENDU_OK $T"
