const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const root=path.join(__dirname,'../public');
function boot(){
 const store=new Map(),elements=new Map(),classes=new Set();
 function el(k){if(!elements.has(k))elements.set(k,{innerHTML:'',textContent:'',value:'',checked:false,hidden:false,dataset:{},style:{},classList:{toggle(){},contains(){return false},remove(){}},setAttribute(){},addEventListener(){},querySelectorAll(){return []},focus(){},scrollIntoView(){}});return elements.get(k)}
 const doc={body:{dataset:{},classList:{toggle(k,v){if(v)classes.add(k);else classes.delete(k)}}},querySelector:el,addEventListener(){},createElement:()=>el('created')};
 const c=vm.createContext({document:doc,localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,v),removeItem:k=>store.delete(k)},window:{scrollTo(){}},navigator:{},setTimeout,clearTimeout,setInterval,clearInterval,Date,console,confirm:()=>true,fetch:async()=>({ok:false})});
 for(const f of ['core.js','workspace.js','py4dsai-guide.js','math-format.js','math-cache.js','app.js'])vm.runInContext(fs.readFileSync(path.join(root,f),'utf8'),c);
 return {c,run:s=>vm.runInContext(s,c),el};
}
test('all core views render with a populated Python bank',()=>{
 const {run,el}=boot();
 const files=JSON.parse(fs.readFileSync(path.join(root,'python-bank/index.json'))).files;
 const raw=files.flatMap(f=>JSON.parse(fs.readFileSync(path.join(root,f))).questions);
 run('course=meta.courses.find(c=>c.id==="python-ds-ai");db=W.empty();db.theme="light";db.bank='+JSON.stringify(raw)+'.map(C.normalize);loading=false;');
 for(const view of ['library','home','guide','study','bank','review','progress','import']){
   run('view='+JSON.stringify(view)+';render()');assert.ok(el('#app').innerHTML.includes('<'),view);
 }
 run('view="home";render()');assert.equal((el('#app').innerHTML.match(/chapter-row/g)||[]).length,9);
 run('session={questions:[{q:db.bank[0],order:[0,1,2,3],pick:null,checked:false,marked:false}],mode:"learn",index:0,started:Date.now()};view="quiz";render()');
 assert.match(el('#app').innerHTML,/Kiểm tra đáp án/);assert.doesNotMatch(el('#app').innerHTML,/feedback-card/);
 run('current().pick=0;current().checked=true;render()');assert.match(el('#app').innerHTML,/feedback-card/);assert.match(el('#app').innerHTML,/Định vị tài liệu/);
 run('session.mode="exam";current().checked=false;render()');assert.doesNotMatch(el('#app').innerHTML,/Kiểm tra đáp án/);
 run('lastResult={items:[{...current(),correct:false}],mode:"exam"};view="result";render()');assert.match(el('#app').innerHTML,/data-result-filter="wrong"/);
 run('resultFilter="correct";render()');assert.match(el('#app').innerHTML,/Không có câu trong nhóm này/);
});
