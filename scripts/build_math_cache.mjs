import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const M=require('../public/math-format.js');
const katex=(await import(process.env.KATEX_MODULE||'katex')).default;
const pub=new URL('../public/',import.meta.url);
const files=JSON.parse(fs.readFileSync(new URL('python-bank/index.json',pub),'utf8')).files;
const qs=files.flatMap(f=>JSON.parse(fs.readFileSync(new URL(f,pub),'utf8')).questions);
const cache={};let errors=[];
function collect(v,answer=false){
 for(const p of M.parts(v,{auto:true,answer})){
  if(p.kind!=='math'||M.nativeNumber(p.value))continue;
  const key=(p.block?'D:':'I:')+p.value;if(cache[key])continue;
  try{cache[key]=katex.renderToString(p.value,{output:'mathml',displayMode:!!p.block,throwOnError:true,trust:false,maxExpand:250,maxSize:20,strict:'ignore'})}
  catch(e){errors.push([p.value,e.message])}
 }
}
for(const q of qs){[q.question,q.explanation,q.trap,q.takeaway,...(q.analysis||[])].forEach(v=>collect(v));q.options.forEach(v=>collect(v,true))}
for(const c of require('../public/py4dsai-guide.js'))for(const s of c.sections)s.paragraphs.forEach(v=>collect(v));
if(errors.length)throw Error(JSON.stringify(errors.slice(0,10)));
fs.writeFileSync(new URL('math-cache.js',pub),'/* Generated MathML for the published study bank. */\n(function(root){root.StudyMathCache='+JSON.stringify(cache)+'})(typeof globalThis!=="undefined"?globalThis:this);\n');
console.log('cached formulas:',Object.keys(cache).length);
