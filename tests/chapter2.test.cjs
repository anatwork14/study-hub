const test=require('node:test'),assert=require('node:assert/strict'),C=require('../public/core.js'),fs=require('node:fs');
const result=C.parse(fs.readFileSync(require('node:path').join(__dirname,'../public/bank.json'),'utf8'),1);
const bank=result.valid.filter(q=>q.chapter===2);
test('100 chapter II questions retain stable global numbers, options and published source',()=>{
 assert.equal(result.errors.length,0);assert.equal(bank.length,100);
 assert.deepEqual(bank.map(q=>q.id),Array.from({length:100},(_,i)=>'C2-Q'+(i+101)));
 assert.deepEqual(C.audit(bank).answers,[25,25,25,25]);
 assert.ok(bank.every(q=>q.published&&q.explanation&&q.source&&q.knowledgeIds.length&&q.trap));
});
test('corrected errors and choice labels',()=>{
 let q=id=>bank.find(q=>q.id==='C2-Q'+id);
 assert.match(q(183).question,/nghiên cứu/);
 assert.match(q(176).options[q(176).answer],/Đông Dương Cộng sản Đảng và An Nam Cộng sản Đảng/);
 assert.match(q(186).explanation,/Không gán/);
 assert.match(q(150).question,/IV\./);
});
