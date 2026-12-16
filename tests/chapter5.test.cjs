const test=require('node:test'),assert=require('node:assert/strict'),C=require('../public/core.js'),fs=require('node:fs');
const result=C.parse(fs.readFileSync(require('node:path').join(__dirname,'../public/bank.json'),'utf8'),1),bank=result.valid.filter(q=>q.chapter===5);
test('100 chapter V questions retain stable IDs and balanced answers',()=>{
 assert.equal(result.errors.length,0);assert.equal(bank.length,100);
 assert.deepEqual(bank.map(q=>q.id),Array.from({length:100},(_,i)=>'C5-Q'+(i+401)));
 assert.deepEqual(C.audit(bank).answers,[25,25,25,25]);
 assert.ok(bank.every(q=>q.published&&q.source&&q.explanation&&q.knowledgeIds.length&&q.trap));
});
test('chapter V source corrections and all six chapters',()=>{
 let q=id=>bank.find(q=>q.id==='C5-Q'+id);
 assert.match(q(413).question,/thứ ba/);
 assert.match(q(433).question,/III\.3/);
 assert.equal(q(465).options[q(465).answer],'I, III và IV.');
 assert.match(q(477).options[q(477).answer],/sức mạnh tổng hợp/);
 assert.equal(result.valid.length,600);
 for(let n=1;n<=6;n++)assert.equal(result.valid.filter(q=>q.chapter===n).length,100);
 assert.deepEqual(C.audit(result.valid).answers,[150,150,150,150]);
});
