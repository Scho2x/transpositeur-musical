const {pitchShift,detectKey,encMp3}=require('./worker_test_copy.js');
const sr=44100,len=sr*4;
function sine(f){const a=new Float32Array(len);for(let i=0;i<len;i++)a[i]=0.5*Math.sin(2*Math.PI*f*i/sr);return a}
function freq(x){let c=0;for(let i=sr+1;i<3*sr;i++)if(x[i-1]<0&&x[i]>=0)c++;return c/2}
for(const st of [3,-12,12,-24,24,15,-9]){
  const t0=Date.now();const [L,R]=pitchShift([sine(440),sine(330)],st,1);
  let rms=0;for(let i=sr;i<3*sr;i++)rms+=L[i]*L[i];rms=Math.sqrt(rms/(2*sr));
  console.log(st,'L',freq(L),'exp',(440*2**(st/12)).toFixed(2),'R',freq(R),'exp',(330*2**(st/12)).toFixed(2),'rms',rms.toFixed(3),'len',L.length===len,Date.now()-t0,'ms');
}
const mix=new Float32Array(len);
for(const m of [57,60,64,69,62,65,71,64,57,45]){const f=440*2**((m-69)/12);for(let i=0;i<len;i++)mix[i]+=0.1*Math.sin(2*Math.PI*f*i/sr)}
console.log(JSON.stringify(detectKey(mix,sr)));


let t0;
t0=Date.now();const p=encMp3([sine(440),sine(440)],sr,320,1,1);console.log('mp3 bytes',p.reduce((a,b)=>a+b.length,0),Date.now()-t0,'ms');
