const test=require('node:test'),assert=require('node:assert/strict');
const source=require('../public/sources.json'),bank=require('../public/bank.json').questions;
test('all published questions link to source passages',()=>{assert.equal(Object.keys(source.questions).length,bank.length);for(const q of bank){let paths=source.questions[q.id];assert.ok(paths?.length,q.id);for(const key of paths){assert.ok(source.passages[key],key);assert.ok(source.passages[key].paragraphs.every(p=>p.length>40),key)}}});
test('every slide reference has corresponding excerpt',()=>{for(const p of Object.values(source.passages))for(const n of p.slides)assert.ok(source.slides[n],n);for(const slides of Object.values(source.extraSlides))for(const n of slides)assert.ok(source.slides[n],n)});
test('development excerpt preserves both paragraphs and lecture citation',()=>{let p=source.passages.development;assert.equal(p.pages,'25');assert.equal(p.paragraphs.length,2);assert.match(p.paragraphs[0],/điều kiện lịch sử mới/);assert.match(p.paragraphs[1],/khẳng định cái mới, phủ định cái cũ/);assert.deepEqual(p.slides,[25]);for(const id of ['C1-Q025','C1-Q051','C1-Q074'])assert.ok(source.questions[id].includes('development'))});
test('all referenced slides have original full-slide WebP assets',()=>{
 const fs=require('node:fs'),path=require('node:path');
 const nums=Object.keys(source.slides);
 assert.ok(nums.length>=18);
 for(const n of nums){
  const file=path.join(__dirname,'../public/slides/slide-'+n.padStart(3,'0')+'.webp');
  const image=fs.readFileSync(file);
  assert.equal(image.toString('ascii',0,4),'RIFF');
  assert.equal(image.toString('ascii',8,12),'WEBP');
  assert.ok(image.length>10000,n);
 }
 const app=fs.readFileSync(path.join(__dirname,'../public/app.js'),'utf8');
 assert.match(app,/slide-image.*loading="lazy"/);
 assert.match(app,/slide-transcript/);
});
