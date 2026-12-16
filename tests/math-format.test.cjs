const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),M=require('../public/math-format.js');require('../public/math-cache.js');
test('all recognized formulas in published Python bank render offline as MathML',()=>{
 const files=JSON.parse(fs.readFileSync('public/python-bank/index.json')).files;
 const qs=files.flatMap(f=>JSON.parse(fs.readFileSync('public/'+f)).questions);let count=0;
 for(const q of qs)for(const [v,answer] of [...[q.question,q.explanation,q.trap,q.takeaway].map(v=>[v,false]),...q.options.map(v=>[v,true])]){
   const html=M.render(v,{auto:true,answer});assert.ok(!html.includes('math-fallback'),q.id+' '+v);
   count+=(html.match(/<math\b/g)||[]).length
 }
 console.log('MathML spans:',count);assert.ok(count>1000,count)
});
test('explicit LaTeX delimiters, source prose and literal Python are distinguished',()=>{
 assert.equal(M.parts('Giá trị \\(x^2\\)',{}).find(x=>x.kind==='math').value,'x^2');
 assert.equal(M.parts('$$\\frac{1}{2}$$',{}).find(x=>x.kind==='math').block,true);
 assert.equal(M.parts('\\frac{1}{2}',{answer:true})[0].kind,'math');
 const code=String.fromCharCode(96).repeat(3)+'python\nprint(1/2)\n'+String.fromCharCode(96).repeat(3);
 assert.match(M.render(code,{auto:true}),/print\(1\/2\)/);
 assert.doesNotMatch(M.render(code,{auto:true}),/<math/);
 assert.doesNotMatch(M.render('Chi phí $2/triệu, $6/triệu',{auto:true}),/<math/);
 assert.match(M.render('<script>alert(1)</script>'),/&lt;script&gt;/);
});
test('numeric fractions, tensor shapes, assignments and percentages use native MathML',()=>{
 for(const x of ['11/12','(3, 4)','TP=13','20%','[1 0]','0.123'])assert.match(M.render(x,{auto:true,answer:true}),/<math\b/,x);
 assert.match(M.render('11/12',{auto:true}),/<mfrac>/)
});
