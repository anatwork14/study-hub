const test=require('node:test'),assert=require('node:assert/strict'),C=require('../public/core.js'),fs=require('node:fs');
const result=C.parse(fs.readFileSync(require('node:path').join(__dirname,'../public/bank.json'),'utf8'),1),bank=result.valid.filter(q=>q.chapter===6);
test('100 chapter VI questions retain stable IDs and balanced answers',()=>{
 assert.equal(result.errors.length,0);assert.equal(bank.length,100);
 assert.deepEqual(bank.map(q=>q.id),Array.from({length:100},(_,i)=>'C6-Q'+(i+501)));
 assert.deepEqual(C.audit(bank).answers,[25,25,25,25]);
 assert.ok(bank.every(q=>q.published&&q.source&&q.explanation&&q.knowledgeIds.length&&q.trap));
});
test('chapter VI source corrections follow actual slides',()=>{
 let q=id=>bank.find(q=>q.id==='C6-Q'+id);
 assert.match(q(503).options[q(503).answer],/Giải phóng chính trị/);
 assert.doesNotMatch(q(530).question,/Bức ảnh/);
 assert.match(q(540).explanation,/nêu gương/);
 assert.match(require('../public/sources.json').passages['c6-motivation'].paragraphs[0],/năm phương diện/);
});
