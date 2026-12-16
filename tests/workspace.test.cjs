const test=require('node:test'),assert=require('node:assert/strict'),W=require('../public/workspace.js'),C=require('../public/core.js');
function memory(seed={}){const m=new Map(Object.entries(seed));return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,v),removeItem:k=>m.delete(k)}}
const q={id:'same-id',question:'What is x?',options:['a','b','c','d'],answer:1,chapter:8};
test('migration retains study state and separates public questions from local data',()=>{let old={bank:[{...q,published:true},{...q,id:'local'}],attempts:[{id:'same-id',correct:true}],sessions:[{date:1}],saved:['same-id'],active:{questions:[{q}],index:0},theme:'dark'};let st=memory({[W.LEGACY]:JSON.stringify(old)}),r=W.load(st);assert.equal(r.meta.courses.length,2);assert.equal(r.meta.theme,'dark');assert.equal(r.legacyCache.bank.length,2);let data=W.get(st,'tthcm');assert.equal(data.bank.length,1);assert.equal(data.attempts.length,1);assert.equal(data.active.index,0);assert.deepEqual(data.saved,['same-id']);assert.equal(W.get(st,'python-ds-ai').attempts.length,0);assert.equal(st.getItem(W.LEGACY),null)});
test('local banks, saved markers and attempts isolate colliding IDs',()=>{let st=memory();W.load(st);W.persist(st,'tthcm',{...W.empty(),bank:[{...q,published:true}],attempts:[{id:q.id,correct:true}],saved:[q.id]});W.persist(st,'python-ds-ai',{...W.empty(),bank:[q],attempts:[{id:q.id,correct:false}]});assert.equal(W.get(st,'tthcm').bank.length,0);assert.equal(W.get(st,'python-ds-ai').bank.length,1);assert.equal(W.get(st,'python-ds-ai').attempts[0].correct,false);assert.deepEqual(W.get(st,'python-ds-ai').saved,[])});
test('course creation and public/local bank merge',()=>{let st=memory(),m=W.load(st).meta,c=W.addCourse(m,'Machine Learning',['Basics','Models']);W.metaSave(st,m);assert.ok(W.load(st).meta.courses.some(v=>v.id===c.id));assert.equal(W.merge([{...q}], [{...q,question:'local revision'}])[0].question,'local revision')});
test('Python course supports chapters above six and fenced code indentation',()=>{let r=C.parse(JSON.stringify([{...q,question:'Python?'}]),8);assert.equal(r.errors.length,0);assert.equal(r.valid[0].chapter,8);let md='### Câu 1\nOutput?\n```python\nfor i in range(2):\n    print(i)\n```\nA. 0\nB. 0 1\nC. 2\nD. 1\nĐáp án: B';let p=C.parse(md,8);assert.equal(p.errors.length,0);assert.match(p.valid[0].question,/\n    print\(i\)/)});
test('official nine-session guide covers all 520 pages and is available on upgrade',()=>{const g=require('../public/py4dsai-guide.js');assert.equal(g.length,9);assert.equal(g.reduce((a,c)=>a+c.pages,0),520);assert.equal(g.reduce((a,c)=>a+c.sections.length,0),56);g.forEach((c,i)=>{assert.equal(c.id,i+1);assert.equal(c.title,W.defaults[1].chapters[i]);c.sections.forEach(s=>{assert.ok(s.slides);assert.equal(s.paragraphs.length,3)})});const old=['Python cơ bản, kiểu dữ liệu và toán tử','Điều kiện, vòng lặp và hàm','List, tuple, set và dictionary','Comprehension, xử lý chuỗi và tệp','NumPy và tính toán mảng','Pandas và xử lý dữ liệu','Trực quan hóa dữ liệu','Machine Learning & AI cơ bản'];let st=memory({[W.META]:JSON.stringify({version:2,theme:'light',selected:'python-ds-ai',courses:[{id:'python-ds-ai',chapters:old}]})});assert.equal(W.load(st).meta.courses[1].chapters.length,9);W.persist(st,'python-ds-ai',{...W.empty(),bank:[q]});assert.equal(W.load(st).meta.courses[1].chapters.length,8)});

test('published Python bank has nine balanced chapters and complete explanations',()=>{
 const fs=require('node:fs'),path=require('node:path'),root=path.join(__dirname,'../public');
 const index=JSON.parse(fs.readFileSync(path.join(root,W.defaults[1].bank)));
 const questions=index.files.flatMap(f=>JSON.parse(fs.readFileSync(path.join(root,f))).questions).map(C.normalize);
 assert.equal(questions.length,W.defaults[1].publishedCount);
 assert.equal(new Set(questions.map(q=>q.id)).size,900);
 assert.equal(new Set(questions.map(q=>q.question)).size,900);
 for(let c=1;c<=9;c++){
   const chapter=questions.filter(q=>q.chapter===c);
   assert.equal(chapter.length,100);
   const report=C.audit(chapter);
   assert.deepEqual(report.answers,[25,25,25,25]);
   assert.equal(report.source,100);assert.equal(report.explanations,100);
   assert.ok(chapter.every(q=>q.published&&q.source.includes('Slide')&&q.difficulty));
 }
 assert.ok(questions.some(q=>q.question.includes('```python')));
 assert.ok(questions.some(q=>q.trap));
});
