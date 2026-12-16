const test=require('node:test'),assert=require('node:assert/strict'),C=require('../public/core.js'),fs=require('node:fs');
const result=C.parse(fs.readFileSync(require('node:path').join(__dirname,'../public/bank.json'),'utf8'),1);
const bank=result.valid.filter(q=>q.chapter===1);
test('all 100 chapter one questions validate',()=>{assert.equal(result.errors.length,0);assert.equal(bank.length,100);assert.equal(new Set(bank.map(q=>q.id)).size,100);assert.ok(bank.every(q=>q.published&&q.explanation&&q.source&&q.knowledgeIds.length&&q.trap));});
test('balanced answer distribution and stable answer under option shuffle',()=>{assert.deepEqual(C.audit(bank).answers,[25,25,25,25]);for(const q of bank){let order=C.shuffle([0,1,2,3]);assert.equal(order[order.indexOf(q.answer)],q.answer);}});
test('multi-statement stems survive import',()=>{assert.match(bank.find(q=>q.id==='C1-Q041').question,/IV\./);assert.match(bank.find(q=>q.id==='C1-Q073').question,/IV\./)});
test('corrected historical distinctions',()=>{let q=bank.find(q=>q.id==='C1-Q001');assert.match(q.explanation,/đã xuất hiện trong định nghĩa Đại hội IX/);assert.doesNotMatch(bank.find(q=>q.id==='C1-Q010').question,/2\/9\/1969/);});
