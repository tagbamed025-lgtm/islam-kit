// Whisper segment par segment (coupé aux silences) : plus fiable que les fenêtres de 30 s
import { pipeline, env } from '@xenova/transformers';
import fs from 'fs'; import {spawnSync} from 'child_process';
env.localModelPath='/home/claude/travail/VID-04-jafar/asr/package/models/'; env.allowRemoteModels=false;
const buf=fs.readFileSync('audio/voix16.f32'); const A=new Float32Array(buf.buffer,buf.byteOffset,buf.length/4);
const r=spawnSync('ffmpeg',['-i','audio/voix_t.wav','-af','silencedetect=noise=-36dB:d=0.3','-f','null','-']).stderr.toString();
const a=[...r.matchAll(/silence_start: ([\d.]+)/g)].map(x=>+x[1]),b=[...r.matchAll(/silence_end: ([\d.]+)/g)].map(x=>+x[1]);
const mid=a.map((x,i)=>(x+(b[i]??x+.3))/2),D=A.length/16000;const cut=[0];
for(let i=0;i<mid.length;i++){const n=mid[i+1]??D;if(n-cut[cut.length-1]>14)if(mid[i]>cut[cut.length-1]+1)cut.push(mid[i]);}cut.push(D);
const asr=await pipeline('automatic-speech-recognition','Xenova/whisper-small',{quantized:true});const out=[];
for(let i=0;i<cut.length-1;i++){const s=cut[i],e=cut[i+1];const o=await asr(A.slice(s*16000|0,e*16000|0),{language:'french',task:'transcribe',return_timestamps:'word'});
  for(const c of o.chunks){const t0=Math.min(e,s+c.timestamp[0]),t1=Math.min(e,s+(c.timestamp[1]??c.timestamp[0]+.3));out.push({text:c.text,timestamp:[t0,t1]});}console.log(s.toFixed(1),e.toFixed(1),o.text);}
fs.writeFileSync('align_words.json',JSON.stringify({chunks:out}));
