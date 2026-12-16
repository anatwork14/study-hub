/* Study Hub math presentation. Rendering does not change question IDs or grading. */
(function(root,factory){const api=factory();if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.StudyMath=api})(typeof globalThis!=='undefined'?globalThis:this,function(){
'use strict';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nl=s=>esc(s).replace(/\n/g,'<br>');
const S=String.raw;
const exact=[
 ['Precision=TP/(TP+FP); Recall=TP/(TP+FN); Accuracy=(TP+TN)/N; F1=2TP/(2TP+FP+FN); Specificity=TN/(TN+FP); FPR=FP/(FP+TN).',S`\[\begin{aligned}\operatorname{Precision}&=\frac{TP}{TP+FP}\\\operatorname{Recall}&=\frac{TP}{TP+FN}\\\operatorname{Accuracy}&=\frac{TP+TN}{N}\\F_1&=\frac{2TP}{2TP+FP+FN}\\\operatorname{Specificity}&=\frac{TN}{TN+FP}\\\operatorname{FPR}&=\frac{FP}{FP+TN}\end{aligned}\]`],
 ['Recall=TP/(TP+FN)=0',S`\(\operatorname{Recall}=\frac{TP}{TP+FN}=0\)`],
 ['R²=1-SSE/SST',S`\(R^2=1-\frac{SSE}{SST}\)`],
 ['Loss = -ln(p_true)',S`\(L=-\ln(p_{\mathrm{true}})\)`],
 ['(x-min)/(max-min)=1.5',S`\(\frac{x-\min}{\max-\min}=1.5\)`],
 ['(x-mu)/sigma=2',S`\(\frac{x-\mu}{\sigma}=2\)`],
 ['ceil(N/32)',S`\(\left\lceil\frac{N}{32}\right\rceil\)`],
 ['ceil((N-50)/40)+1',S`\(\left\lceil\frac{N-50}{40}\right\rceil+1\)`],
 ['exp(1)/(1+exp(1))≈0.731',S`\(\frac{e^1}{1+e^1}\approx0.731\)`],
 ['Cost = input·2/1e6 + output·6/1e6',S`\(\operatorname{Cost}=\frac{2N_{\mathrm{in}}}{10^6}+\frac{6N_{\mathrm{out}}}{10^6}\)`],
 ['Dot = i²; norms = i và sqrt(2)i, quotient=1/sqrt(2)',S`Tích vô hướng \(i^2\); chuẩn \(i\) và \(\sqrt{2}i\), tỷ số \(\frac{1}{\sqrt{2}}\)`],
 ['x ← x - lr*(2x) = 0.8x',S`\(x\leftarrow x-\eta(2x)=0.8x\)`],
 ['dy/dx = 2x + 3',S`\(\frac{dy}{dx}=2x+3\)`],
 ['dL/dx=2a·2=8x',S`\(\frac{dL}{dx}=2a\cdot2=8x\)`],
 ['3x²',S`\(3x^2\)`],
 ['N mod batch_size = 7',S`\(N\bmod\mathrm{batch\_size}=7\)`],
 ['(2i+10)-(i+2)-(i+3)=5',S`\((2i+10)-(i+2)-(i+3)=5\)`],
 ['d(A)=10i, d(B)=i+1',S`\(d(A)=10i,\quad d(B)=i+1\)`],
 ['d1=1, d2=0.707',S`\(d_1=1,\quad d_2=0.707\)`],
 ['b[1,2]=a[2,1]=2*m+1',S`\(b[1,2]=a[2,1]=2m+1\)`],
 ['RMSE là căn trung bình bình phương error, không phải mean error.',S`\(\operatorname{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n} e_i^2}\). RMSE là căn trung bình bình phương error, không phải mean error.`]
];
const num='-?\\d+(?:\\.\\d+)?';
const tuple=new RegExp('\\(\\s*'+num+'(?:\\s*,\\s*'+num+')+(?:\\s*,)?\\s*\\)|\\(\\s*'+num+'\\s*,\\s*\\)','g');
// Protect literal code and explicitly delimited math before applying auto-detection.
const token=/```[^\n]*\n[\s\S]*?```|`[^`\n]+`|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|\$\$[\s\S]*?\$\$|(?<![\\$])\$(?!\$)[^$\n]+?\$(?![\d$])/g;
function explicitParts(raw){const out=[];let at=0;for(const m of raw.matchAll(token)){if(m.index>at)out.push({kind:'text',value:raw.slice(at,m.index)});const v=m[0];if(v.startsWith('```'))out.push({kind:'blockcode',value:v.replace(/^```[^\n]*\n/,'').replace(/```$/,'')});else if(v.startsWith('`'))out.push({kind:'code',value:v.slice(1,-1)});else{const block=v.startsWith('$$')||v.startsWith('\\['),n=v.startsWith('\\')||block?2:1;out.push({kind:'math',value:v.slice(n,-n),block})}at=m.index+v.length}if(at<raw.length)out.push({kind:'text',value:raw.slice(at)});return out}
function annotate(text){
  for(const [from,to] of exact)text=text.split(from).join(to);
  return explicitParts(text).flatMap(part=>{
    if(part.kind!=='text')return [part];
    // Only unambiguous patterns. Never interpret arbitrary Python expressions or dates as LaTeX.
    const source=part.value;const hits=[];
    const add=(re,fn)=>{for(const m of source.matchAll(re))hits.push({start:m.index,end:m.index+m[0].length,tex:fn(m),original:m[0]})};
    add(/\b(?:TP|FP|TN|FN|T|x|lr|min|max|mean|std|batch|k)\s*=\s*-?\d+(?:\.\d+)?\b/g,m=>m[0].replace(/\b(TP|FP|TN|FN|lr|min|max|mean|std|batch)\b/g,x=>'\\mathrm{'+x+'}'));
    add(/\b(?:loss|y|a)\s*=\s*(?:\d+\s*\*\s*)?[ax]\*\*[23](?:\s*\+\s*\d+\s*\*\s*x)?|\ba\s*=\s*2\*x\b/g,m=>m[0].replace(/\*\*/g,'^').replace(/\*/g,'').replace(/loss/g,'L'));
    add(/\b\d+\s*\/\s*\d+(?![\d/])/g,m=>'\\frac{'+m[0].split('/')[0].trim()+'}{'+m[0].split('/')[1].trim()+'}');
    add(tuple,m=>'\\left('+m[0].slice(1,-1).trim().replace(/\s*,\s*/g,',\\,')+'\\right)');
    add(/\b\d+(?:\.\d+)?%/g,m=>m[0].replace('%','\\%'));
    add(/\b\d+\s*×\s*\d+\b/g,m=>m[0].replace('×','\\times '));
    add(/\b(?:[A-Za-z]|[0-9]+[a-zA-Z])[²³]/g,m=>m[0].replace('²','^2').replace('³','^3'));
    add(/\b(?:10|2)\^\d+\b/g,m=>m[0].replace(/\^(\d+)/,'^{$1}'));
    // Match earliest and longest and never reformat inside recognized spans.
    hits.sort((a,b)=>a.start-b.start||b.end-a.end);let at=0;const result=[];for(const h of hits){if(h.start<at)continue;if(h.start>at)result.push({kind:'text',value:source.slice(at,h.start)});result.push({kind:'math',value:h.tex,block:false,original:h.original});at=h.end}if(at<source.length)result.push({kind:'text',value:source.slice(at)});return result;
  });
}
function parts(raw,{auto=false,answer=false}={}){
 raw=String(raw??'');
 if(answer&&/^(?:\\(?:frac|sqrt|begin|sum|int|log|ln|mathbf|mathrm|left|alpha|beta|gamma|theta|mu|sigma)|[A-Za-z0-9]+\^)/.test(raw.trim())&&!raw.includes('$')&&!raw.startsWith('\\(')&&!raw.startsWith('\\['))return [{kind:'math',value:raw.trim(),block:false,original:raw}];
 if(auto&&answer&&/^-?\d+(?:\.\d+)?(?:%)?$/.test(raw.trim()))return [{kind:'math',value:raw.trim().replace('%','\\%'),block:false,original:raw}];
 if(auto&&answer&&/^\[\s*-?\d+(?:\.\d+)?(?:[ ,]+-?\d+(?:\.\d+)?)*\s*\]$/.test(raw.trim()))return [{kind:'math',value:'\\left['+raw.trim().slice(1,-1).trim().replace(/\s*,\s*/g,',\\,').replace(/ +/g,'\\,')+'\\right]',block:false,original:raw}];
 return explicitParts(raw).flatMap(p=>auto&&p.kind==='text'?annotate(p.value):[p]);
}
function nativeNumber(tex){
 const math=body=>'<math xmlns="http://www.w3.org/1998/Math/MathML"><mrow>'+body+'</mrow></math>';
 const mn=n=>'<mn>'+esc(n)+'</mn>',mi=n=>'<mi>'+esc(n)+'</mi>',mo=n=>'<mo>'+esc(n)+'</mo>';
 if(/^-?\d+(?:\.\d+)?(?:\\%)?$/.test(tex))return math(mn(tex.replace('\\%',''))+(tex.endsWith('\\%')?mo('%'):''));
 let m=tex.match(/^\\left([([])([\s\d.,\\-]+)\\right([)\]])$/);
 if(m)return math(mo(m[1])+m[2].replace(/\\,/g,' ').match(/-?\d+(?:\.\d+)?|,| +/g).map(x=>x===','?mo(','):x.trim()?mn(x):'<mspace width="0.16em"/>').join('')+mo(m[3]));
 m=tex.match(/^(?:\\mathrm\{([A-Za-z]+)\}|([A-Za-z]))\s*=\s*(-?\d+(?:\.\d+)?)$/);
 if(m)return math((m[1]?'<mi mathvariant="normal">'+esc(m[1])+'</mi>':mi(m[2]))+mo('=')+mn(m[3]));
 m=tex.match(/^\\frac\{(-?\d+)\}\{(-?\d+)\}$/);
 if(m)return math('<mfrac>'+mn(m[1])+mn(m[2])+'</mfrac>');
 m=tex.match(/^(\d+)\s*\\times\s*(\d+)$/);
 if(m)return math(mn(m[1])+mo('×')+mn(m[2]));
 return null
}
function render(raw,options={}){
 const engine=options.engine||((typeof globalThis!=='undefined')?globalThis.katex:null),cache=options.cache||((typeof globalThis!=='undefined')?globalThis.StudyMathCache:null)||{};
 return parts(raw,options).map(p=>{
  if(p.kind==='text')return nl(p.value);
  if(p.kind==='blockcode')return '<pre class="python-code"><code>'+esc(p.value)+'</code></pre>';
  if(p.kind==='code')return '<code class="inline-code">'+esc(p.value)+'</code>';
  const key=(p.block?'D:':'I:')+p.value;
  let body=Object.prototype.hasOwnProperty.call(cache,key)?cache[key]:nativeNumber(p.value);
  if(!body&&engine){try{body=engine.renderToString(p.value,{output:'mathml',displayMode:!!p.block,throwOnError:true,trust:false,maxExpand:250,maxSize:20,strict:'ignore'});}catch{}}
  if(!body)body='<code class="math-fallback" data-tex="'+esc(p.value)+'" data-display="'+(p.block?'1':'0')+'" title="Công thức LaTeX">'+esc(p.original||p.value)+'</code>';
  return '<span class="study-math '+(p.block?'math-display':'math-inline')+'">'+body+'</span>';
 }).join('');
}
function upgrade(doc){const engine=globalThis.katex;if(!engine)return;for(const el of doc.querySelectorAll('.math-fallback[data-tex]')){try{el.outerHTML=engine.renderToString(el.dataset.tex,{output:'mathml',displayMode:el.dataset.display==='1',throwOnError:true,trust:false,maxExpand:250,maxSize:20,strict:'ignore'})}catch{}}}
return {parts,render,nativeNumber,upgrade};
});
