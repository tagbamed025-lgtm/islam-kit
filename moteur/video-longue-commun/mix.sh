DUR=$(python3 -c "import json;print(json.load(open('data.json'))['DUR'])")
ffmpeg -y -v error -i audio/voice_final.wav -i audio/sfx.wav -i audio/pad.wav -filter_complex "
[0:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,apad=whole_dur=$DUR,asplit=2[v1][v2];
[2:a]aresample=48000,volume=${PADV:-0.26}[pd];
[pd][v2]sidechaincompress=threshold=0.03:ratio=6:attack=10:release=400[pdk];
[v1][1:a][pdk]amix=inputs=3:duration=first:normalize=0:weights='1 0.9 1',atrim=0:$DUR[o]" -map "[o]" -ar 48000 -c:a pcm_f32le audio/raw.wav
I=$(ffmpeg -i audio/raw.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(-14-($I))")
ffmpeg -y -v error -i audio/raw.wav -af "volume=${G}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled" -ar 48000 -c:a pcm_s16le audio/mix.wav
echo "I=$I gain=$G"
# récitation du Coran : seule, à partir de 0,9 s après l'apparition de la carte (audio/recit.wav, déjà à -14,5 LUFS)
python3 - <<'P'
import json,soundfile as sf,numpy as np
D=json.load(open('data.json'));Q=[q for q in D['qur'] if q.get('audio')]
if Q:
    x,sr=sf.read('audio/mix.wav');x=x if x.ndim>1 else np.stack([x,x],1)
    for q in Q:
        r,s2=sf.read(q['audio']);assert s2==sr;a=int((q['t0']+.9)*sr);assert a+len(r)<=int(q['t1']*sr),'carte trop courte'
        assert np.abs(x[a:a+len(r)]).max()<1e-3,'un autre son sous la récitation'
        x[a:a+len(r)]=r[:,:x.shape[1]]
    sf.write('audio/mix.wav',x,sr,subtype='PCM_16')
P
