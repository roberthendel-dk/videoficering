/* Video-værksted: dansk tale til tekst. Kører i en worker, så siden ikke fryser.
   Modellerne hentes én gang fra Hugging Face og gemmes i browseren. Lyden forlader aldrig computeren.
   Ind:  {type:'start', lyd: Float32Array (16 kHz, mono)}   Ud: {type:'frem'|'faerdig'|'fejl', ...} */
'use strict';
importScripts('ort.wasm.min.js');
ort.env.wasm.wasmPaths=new URL('./',self.location.href).href;ort.env.wasm.numThreads=1;
const HF='https://huggingface.co/RyeAI/',E=HF+'ekko-v1-tiny/resolve/3658535e7b2fa98d5d9aad8114573c0fab1e6203/onnx-sherpa/',T=HF+'ekko-pnc/resolve/db9277e4fad23054585999053b38338353d26fc5/';
/* Faste versioner med kontrolsum, så indholdet ikke kan skifte uden at blive opdaget */
const FILER={encoder:[E+'encoder.int8.onnx',131201109,'e7ee366cb92cbf5b14beee01f04245293185ec3b271bb12acd7715e94d1f4cf2'],decoder:[E+'decoder.int8.onnx',3328663,'09beaa741719190c0052566a0785de0de212f1b89b0e8e8293fe08e1d0ebb352'],joiner:[E+'joiner.onnx',3071309,'7b51320e78eb4bc57f4fdc32783be4deeba1a6ecdbaf006681fc0a30e732c0c2'],
  tegn:[T+'pnc.int8.onnx',22424745,'3ddf403a56d5df2e0d334e1ebd6e5518eb24d60fdbf69b61016a8f7a8ee5b231'],ordbog:[T+'tokenizer.json',2301084,'a1e0d43ee307ad7a1ccc23e6e5398d877a68ca7f576067ac507625a0d50e9502']};
const LAGER='video-vaerksted-tale-1',HZ=16000,SYMB=['','e','r','n','t','i','a','s','d','l','o','g','m','k','f','v','b','u','h','p','å','ø','æ','y','j','c','1','0','9','2','8','w','7','6','5','4','3','z','x','é','q','ü'];
/* Modellens tegn: 0 ukendt, 1 er, 2 mellemrum, derefter enkelte bogstaver. 44 betyder intet nyt */
const TOK=['','er',' ',...SYMB.slice(1)],BLANK=44;
const send=(type,x={})=>postMessage({type,...x});
async function hentFil(navn,faerdig,ialt){
  let[url,,sum]=FILER[navn],l=null;try{l=await caches.open(LAGER);let r=await l.match(url);if(r)return new Uint8Array(await r.arrayBuffer())}catch{}
  let r;try{r=await fetch(url,{credentials:'omit',referrerPolicy:'no-referrer'})}catch{throw Error('net')}if(!r.ok)throw Error('net');let dele=[],n=0,q=r.body.getReader();for(;;){let{done,value}=await q.read();if(done)break;dele.push(value);n+=value.length;send('frem',{trin:'hent',x:Math.min(1,(faerdig+n)/ialt)})}
  let b=new Uint8Array(n),i=0;for(let d of dele){b.set(d,i);i+=d.length}
  let h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',b))].map(x=>x.toString(16).padStart(2,'0')).join('');if(h!=sum)throw Error('sum');
  try{await l?.put(url,new Response(b))}catch{}return b}
let M=null;
async function model(){
  if(M)return M;let ud={},f=0,ialt=Object.values(FILER).reduce((s,x)=>s+x[1],0);for(let k of['encoder','decoder','joiner','tegn','ordbog']){let b=await hentFil(k,f,ialt);f+=b.length;ud[k]=b}
  send('frem',{trin:'klargoer',x:0});let s={};for(let k of['encoder','decoder','joiner','tegn'])s[k]=await ort.InferenceSession.create(ud[k],{executionProviders:['wasm']});
  s.ordbog=new Map(Object.entries(JSON.parse(new TextDecoder().decode(ud.ordbog)).model.vocab));return M=s}

/* ---------- Lydtræk som i NVIDIA NeMo: 80 mel-bånd, vindue 25 ms, trin 10 ms ---------- */
const N=512,VIN=400,HOP=160,vindue=Float64Array.from({length:VIN},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/(VIN-1)));
const MEL=(()=>{let f2m=f=>f<1000?f*3/200:15+Math.log(f/1000)/(Math.log(6.4)/27),m2f=m=>m<15?m*200/3:1000*Math.exp((m-15)*Math.log(6.4)/27),top=f2m(HZ/2),p=Array.from({length:82},(_,i)=>m2f(top*i/81)),ud=[];
  for(let b=0;b<80;b++){let v=[],a=p[b],c=p[b+1],d=p[b+2],g=2/(d-a);for(let k=0;k<=N/2;k++){let f=k*HZ/N,x=Math.max(0,Math.min((f-a)/(c-a),(d-f)/(d-c)));if(x>0)v.push([k,x*g])}ud.push(v)}return ud})();
const COS=Float64Array.from({length:N/2},(_,i)=>Math.cos(2*Math.PI*i/N)),SIN=Float64Array.from({length:N/2},(_,i)=>-Math.sin(2*Math.PI*i/N)),VEND=Uint16Array.from({length:N},(_,i)=>{let r=0;for(let b=0;b<9;b++)r|=(i>>b&1)<<(8-b);return r});
function fft(re,im){for(let l=2;l<=N;l*=2){let h=l/2,s=N/l;for(let i=0;i<N;i+=l)for(let k=0;k<h;k++){let c=COS[k*s],d=SIN[k*s],a=i+k,b=a+h,x=re[b]*c-im[b]*d,y=re[b]*d+im[b]*c;re[b]=re[a]-x;im[b]=im[a]-y;re[a]+=x;im[a]+=y}}}
function traek(a){
  let top=0;for(let v of a)top=Math.max(top,Math.abs(v));let g=top>0?.95/top:1,x=new Float64Array(a.length);for(let i=0;i<a.length;i++)x[i]=g*(a[i]-(i?.97*a[i-1]:0));
  let T=Math.floor(a.length/HOP)+1,ud=new Float32Array(80*T),re=new Float64Array(N),im=new Float64Array(N),P=new Float64Array(N/2+1);
  for(let t=0;t<T;t++){re.fill(0);im.fill(0);let s=t*HOP-VIN/2;for(let i=0;i<VIN;i++){let q=s+i;if(q>=0&&q<x.length)re[VEND[i+56]]=x[q]*vindue[i]}fft(re,im);for(let k=0;k<=N/2;k++)P[k]=re[k]*re[k]+im[k]*im[k];for(let b=0;b<80;b++){let e=0;for(let[k,w]of MEL[b])e+=P[k]*w;ud[b*T+t]=Math.log(e+2**-24)}}
  for(let b=0;b<80;b++){let m=0,v=0;for(let t=0;t<T;t++)m+=ud[b*T+t];m/=T;for(let t=0;t<T;t++)v+=(ud[b*T+t]-m)**2;v=Math.sqrt(v/Math.max(1,T-1))+1e-5;for(let t=0;t<T;t++)ud[b*T+t]=(ud[b*T+t]-m)/v}
  return{x:ud,T}}

/* ---------- Lyd til bogstaver ---------- */
const F=(d,s)=>new ort.Tensor('float32',d,s);
async function afkod(s,a,fra){
  let{x,T}=traek(a),e=await s.encoder.run({audio_signal:F(x,[1,80,T]),length:new ort.Tensor('int64',BigInt64Array.from([BigInt(T)]),[1])}),ud=e.outputs.data,[,D,U]=e.outputs.dims,n=Math.min(U,Number(e.encoded_lengths.data[0])),tegn=[];
  let h=F(new Float32Array(640),[1,1,640]),c=F(new Float32Array(640),[1,1,640]),en=new ort.Tensor('int32',Int32Array.from([1]),[1]),forud=k=>s.decoder.run({targets:new ort.Tensor('int32',Int32Array.from([k]),[1,1]),target_length:en,'states.1':h,'onnx::LSTM_3':c}),o=s.decoder.outputNames,d=await forud(BLANK),f=new Float32Array(D);
  for(let t=0;t<n;t++){for(let i=0;i<D;i++)f[i]=ud[i*U+t];for(let g=0;g<10;g++){
      let l=(await s.joiner.run({encoder_outputs:F(f,[1,D,1]),decoder_outputs:d.outputs})).outputs.data,b=0;for(let i=1;i<l.length;i++)if(l[i]>l[b])b=i;if(b==BLANK)break;
      let sum=0;for(let i=0;i<l.length;i++)sum+=Math.exp(l[i]-l[b]);tegn.push({k:TOK[b]||'',t:fra+t*.08,p:1/sum});h=d[o[2]];c=d[o[3]];d=await forud(b)}}
  return tegn}
/* Et ords sikkerhed er det svageste bogstav. Slutningen er næste ords begyndelse eller lidt efter sidste bogstav */
function tilOrd(tegn){let ud=[],o=null;for(let q of tegn){if(q.k==' '||!o){o={w:'',fra:q.t,til:q.t,p:1};ud.push(o)}if(q.k!=' '){if(!o.w)o.fra=q.t;o.w+=q.k;o.til=q.t;o.p=Math.min(o.p,q.p)}}ud=ud.filter(x=>x.w);ud.forEach((x,i)=>{x.til=Math.min(x.til+.24,ud[i+1]?Math.max(ud[i+1].fra,x.til+.04):1e9)});return ud}

/* ---------- Tegnsætning og store bogstaver ---------- */
const MAERKER=['O','O|U',',',',|U','.','.|U','?','?|U','!','!|U'];
function stykker(s,w){let ud=[],i=0;while(i<w.length){let j=w.length,k;for(;j>i;j--){k=s.ordbog.get((i?'##':'')+w.slice(i,j));if(k!=null)break}if(j<=i)return[1];ud.push(k);i=j}return ud}
async function saetTegn(s,ord){
  let P=ord.map(o=>stykker(s,o.w)),i=0,res=new Array(ord.length);
  while(i<ord.length){let j=i,n=2;while(j<ord.length&&n+P[j].length<=126)n+=P[j++].length;if(j==i)j++;let ids=[2],hvor=[];for(let k=i;k<j;k++){hvor.push(ids.length);ids.push(...P[k])}ids.push(3);
    let I=x=>new ort.Tensor('int64',BigInt64Array.from(x.map(BigInt)),[1,x.length]),r=await s.tegn.run({input_ids:I(ids),attention_mask:I(ids.map(()=>1))}),l=r[s.tegn.outputNames[0]],K=l.dims[2];
    /* Vinduerne overlapper med 12 ord, og hvert ord tages fra det vindue, hvor det har mest omkring sig */
    for(let k=i;k<j;k++){if(res[k]!=null&&k<i+6)continue;let a=hvor[k-i]*K,b=0;for(let q=1;q<K;q++)if(l.data[a+q]>l.data[a+b])b=q;res[k]=MAERKER[b]}
    if(j>=ord.length)break;i=Math.max(i+1,j-12)}
  let stor=true;ord.forEach((o,k)=>{let[m,c]=(res[k]||'O').split('|');if(c=='U'||stor)o.w=o.w[0].toUpperCase()+o.w.slice(1);if(m!='O')o.w+=m;stor=m=='.'||m=='?'||m=='!'})}

/* Deler lyden i stykker på 10-22 sekunder, hvor der er mest stille */
function snit(a){let w=HZ/20,n=Math.ceil(a.length/w),r=new Float32Array(n);for(let i=0;i<n;i++){let s=0,e=Math.min(a.length,(i+1)*w);for(let j=i*w;j<e;j++)s+=a[j]*a[j];r[i]=Math.sqrt(s/(e-i*w))}
  let g=i=>{let s=0;for(let k=-2;k<=2;k++)s+=r[Math.max(0,Math.min(n-1,i+k))];return s},ud=[0];while(n-ud.at(-1)>440){let a=ud.at(-1)+200,b=a;for(let i=a;i<a+240;i++)if(g(i)<g(b))b=i;ud.push(b)}return[...ud.map(x=>x*w),a.length]}
onmessage=async({data})=>{if(data.type!='start')return;try{let a=data.lyd,s=await model(),S=snit(a),ord=[];
    for(let i=0;i+1<S.length;i++){send('frem',{trin:'lyt',x:S[i]/a.length});let b=a.subarray(S[i],S[i+1]),top=0;for(let v of b)top=Math.max(top,Math.abs(v));if(top<.002||b.length<1600)continue;ord.push(...tilOrd(await afkod(s,b,S[i]/HZ)))}
    send('frem',{trin:'tegn',x:1});if(ord.length)await saetTegn(s,ord);send('faerdig',{ord})}
  catch(e){send('fejl',{fejl:e?.message||String(e)})}};
