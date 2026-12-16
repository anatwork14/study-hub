const test=require('node:test'),assert=require('node:assert/strict'),C=require('../public/core.js'),fs=require('node:fs');
const result=C.parse(fs.readFileSync(require('node:path').join(__dirname,'../public/bank.json'),'utf8'),1),bank=result.valid.filter(q=>q.chapter===3);
test('100 chapter III questions retain stable IDs and balanced answers',()=>{
 assert.equal(result.errors.length,0);assert.equal(bank.length,100);
 assert.deepEqual(bank.map(q=>q.id),Array.from({length:100},(_,i)=>'C3-Q'+(i+201)));
 assert.deepEqual(C.audit(bank).answers,[25,25,25,25]);
 assert.ok(bank.every(q=>q.published&&q.source&&q.explanation&&q.knowledgeIds.length&&q.trap));
});
test('source corrections and complex stems survive import',()=>{
 let q=id=>bank.find(q=>q.id==='C3-Q'+id);
 assert.match(q(211).options[q(211).answer],/Con đỉa/);
 assert.match(q(261).options[q(261).answer],/bình đẳng về mặt pháp lý/);
 assert.match(q(273).question,/ngoại giao và tài chính/);
 assert.match(q(280).question,/V\./);
});
