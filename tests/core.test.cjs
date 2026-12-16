const test=require('node:test'),assert=require('node:assert/strict'),C=require('../public/core.js');
const q={question:'Q',options:['a','b','c','d'],answer:'B',chapter:2,difficulty:3};
test('JSON import normalizes answers and metadata',()=>{const r=C.parse(JSON.stringify({questions:[q]}),1);assert.equal(r.errors.length,0);assert.equal(r.valid[0].answer,1);assert.equal(r.valid[0].chapter,2);assert.equal(r.valid[0].difficulty,3)});
test('invalid questions report errors',()=>{assert.equal(C.parse(JSON.stringify([{...q,answer:'E'}]),1).errors.length,1);assert.equal(C.parse(JSON.stringify([{...q,options:['a','a','c','d']}]),1).errors.length,1)});
test('Markdown import with answer and source',()=>{let r=C.parse('### Câu 1\nNội dung?\nA. một\nB. hai\nC. ba\nD. bốn\n**Đáp án đúng: B**\n**Giải thích:** vì hai\n**Nguồn:** Slide 5',3);assert.equal(r.errors.length,0);assert.equal(r.valid[0].answer,1);assert.equal(r.valid[0].chapter,3);assert.equal(r.valid[0].source,'Slide 5')});
test('shuffle preserves choices',()=>{assert.deepEqual(C.shuffle([0,1,2,3]).sort(),[0,1,2,3])});
test('stats distinguishes latest status',()=>{let x=C.normalize(q),s=C.stats([x],[{id:x.id,correct:false},{id:x.id,correct:true,uncertain:true}]);assert.equal(s.wrong,0);assert.equal(s.uncertain,1);assert.equal(s.correct,1);assert.equal(s.map[x.id].wrong,1)});
test('audit counts answer and metadata',()=>{let a=C.audit([C.normalize({...q,source:'slide',knowledgeIds:['K1']})]);assert.deepEqual(a.answers,[0,1,0,0]);assert.equal(a.source,1);assert.equal(a.knowledge,1)});
