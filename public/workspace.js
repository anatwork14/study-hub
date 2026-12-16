(function(root,factory){const api=factory();if(typeof module!=='undefined')module.exports=api;else root.StudyWorkspace=api})(typeof globalThis!=='undefined'?globalThis:this,function(){
'use strict';
const META='studyhub.workspace.v2',LEGACY='studyhub.v1',prefix='studyhub.course.';
const defaults=[
{id:'tthcm',name:'Tư tưởng Hồ Chí Minh',short:'TTHCM',description:'Lý luận chính trị · 6 chương',color:'jade',icon:'book',bank:'bank.json',sources:'sources.json',publishedCount:600,chapters:['Đối tượng, chức năng, nhiệm vụ và phương pháp nghiên cứu','Cơ sở, quá trình hình thành và phát triển','Độc lập dân tộc và chủ nghĩa xã hội','Đảng Cộng sản Việt Nam và Nhà nước','Đại đoàn kết toàn dân tộc và đoàn kết quốc tế','Văn hóa, đạo đức và con người']},
{id:'python-ds-ai',name:'Python for Data Science / AI',short:'Python / AI',description:'Lập trình · Phân tích dữ liệu · AI',color:'blue',icon:'code',publishedCount:0,chapters:['Python cơ bản, kiểu dữ liệu và toán tử','Điều kiện, vòng lặp và hàm','List, tuple, set và dictionary','Comprehension, xử lý chuỗi và tệp','NumPy và tính toán mảng','Pandas và xử lý dữ liệu','Trực quan hóa dữ liệu','Machine Learning & AI cơ bản']}
];
const empty=()=>({bank:[],attempts:[],sessions:[],saved:[],active:null});
function read(storage,key){try{return JSON.parse(storage.getItem(key))}catch{return null}}
function safeState(x){const next=empty();if(x&&typeof x==='object'){for(const k of ['bank','attempts','sessions','saved'])if(Array.isArray(x[k]))next[k]=x[k];if(x.active&&Array.isArray(x.active.questions)&&x.active.questions.length)next.active=x.active;}return next}
function load(storage){let meta=read(storage,META);let legacyCache=null;if(!meta||!Array.isArray(meta.courses)){meta={version:2,theme:'light',selected:'tthcm',courses:defaults.map(x=>({...x}))};const old=read(storage,LEGACY);if(old){legacyCache=safeState(old);meta.theme=old.theme==='dark'?'dark':'light';const partial={...legacyCache,bank:legacyCache.bank.filter(q=>!q.published&&!q.demo)};try{storage.setItem(prefix+'tthcm',JSON.stringify(partial));storage.setItem(META,JSON.stringify(meta));storage.removeItem(LEGACY)}catch{/* Retain original data if migration fails. */}}else{try{storage.setItem(META,JSON.stringify(meta))}catch{}}}else{meta.courses=defaults.map(d=>({...d,...meta.courses.find(c=>c.id===d.id),...(d.bank?{bank:d.bank,sources:d.sources,publishedCount:d.publishedCount}: {})})).concat(meta.courses.filter(c=>!defaults.some(d=>d.id===c.id)));}
return {meta,legacyCache}}
function get(storage,id){return safeState(read(storage,prefix+id))}
function persist(storage,id,state){const data=safeState(state);data.bank=data.bank.filter(q=>!q.published&&!q.demo);storage.setItem(prefix+id,JSON.stringify(data))}
function metaSave(storage,meta){storage.setItem(META,JSON.stringify(meta))}
function merge(published,local){const map=new Map(published.map(q=>[q.id,{...q,published:true,demo:false}]));for(const q of local.filter(q=>!q.demo&&!q.published))map.set(q.id,q);return [...map.values()]}
function addCourse(meta,name,chapters){name=name.trim();if(!name)throw Error('Nhập tên môn học.');if(meta.courses.some(c=>c.name.toLowerCase()===name.toLowerCase()))throw Error('Môn học đã tồn tại.');const id='course-'+Date.now().toString(36)+'-'+Math.random().toString(36).slice(2,7);const c={id,name,short:name,description:'Môn học tự tạo',color:'violet',icon:'layers',publishedCount:0,chapters:chapters.length?chapters:['Tổng hợp']};meta.courses.push(c);return c}
return {META,LEGACY,defaults,empty,load,get,persist,metaSave,merge,addCourse};
});
