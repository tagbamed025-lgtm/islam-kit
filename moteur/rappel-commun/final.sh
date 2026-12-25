# usage : final.sh <dossier de travail>  -> <dossier>/out/<TITRE>.mp4 + miniature (25/12/2026)
set -e; E=$(cd "$(dirname "$0")" && pwd); W=$(cd "$1" && pwd)
python3 $E/prep.py $W > $W/prep.log; python3 $E/pad.py $W; python3 $E/sfx.py $W; bash $E/mix.sh $W
rm -rf $W/frames; python3 $E/render.py $W seg 0 2 & A=$!; python3 $E/render.py $W seg 1 2 & B=$!; wait $A; wait $B
python3 $E/thumb.py $W; mkdir -p $W/out; rm -f $W/out/*
T=$(cd $W && python3 -c "import cfg;print(cfg.TITLE.replace(' | ',' – ').replace(' ?','').replace('?','').replace(' :','').replace(':','').replace('/','-'))")
ffmpeg -y -v error -framerate 30 -i $W/frames/f%05d.jpg -i $W/mix.wav -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$W/out/$T.mp4"
cp $W/thumb_v.png $W/out/$(basename $W)_miniature_1080x1920.png; rm -rf $W/frames
