const test=require('node:test'),assert=require('node:assert/strict'),C=require('../public/core.js'),fs=require('node:fs');
const result=C.parse(fs.readFileSync(require('node:path').join(__dirname,'../public/bank.json'),'utf8'),1),bank=result.valid.filter(q=>q.chapter===4);
test('100 chapter IV questions retain stable IDs and balanced answers',()=>{
 assert.equal(result.errors.length,0);assert.equal(bank.length,100);
 assert.deepEqual(bank.map(q=>q.id),Array.from({length:100},(_,i)=>'C4-Q'+(i+301)));
 assert.deepEqual(C.audit(bank).answers,[25,25,25,25]);
 assert.ok(bank.every(q=>q.published&&q.source&&q.explanation&&q.knowledgeIds.length&&q.trap));
});
test('chapter IV source corrections follow actual slides',()=>{
 let q=id=>bank.find(q=>q.id==='C4-Q'+id);
 for(const id of [307,333,366])assert.doesNotMatch(q(id).question,/5 nguyên tắc/);
 assert.match(q(335).explanation,/tám yêu cầu/);
 assert.match(q(383).options[q(383).answer],/đạo luật/);
 assert.match(require('../public/sources.json').passages['c4-concentration'].paragraphs[0],/tám vấn đề/);
});
