// transcription en 2 morceaux (< 30 s chacun) coupés dans un silence : temps justes jusqu'au bout
import { pipeline, env } from '@xenova/transformers';import fs from 'fs';
env.localModelPath='/home/claude/travail/had/asr/package/models/'; env.allowRemoteModels=false;
const asr=await pipeline('automatic-speech-recognition','Xenova/whisper-small',{quantized:true});
for (const id of process.argv.slice(2)){
 const buf=fs.readFileSync(`${id}/voix16.f32`); const a=new Float32Array(buf.buffer,buf.byteOffset,buf.length/4);
 const cut=JSON.parse(fs.readFileSync(`${id}/cut.json`)); const ch=[];
 for(const [s,e] of [[0,cut],[cut,a.length/16000]]){const out=await asr(a.slice(Math.round(s*16000),Math.round(e*16000)),{language:'french',task:'transcribe',return_timestamps:'word'});
  for(const c of out.chunks) ch.push({text:c.text,timestamp:[c.timestamp[0]+s,(c.timestamp[1]??c.timestamp[0]+.3)+s]});}
 fs.writeFileSync(`${id}/align_words.json`,JSON.stringify({chunks:ch})); console.log(id,ch.map(c=>c.text).join(''));
}
