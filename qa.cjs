// Node functional regression test. The browser DOM and storage are simulated.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
process.chdir(__dirname);
const lean=fs.existsSync('course.json'),read=k=>fs.readFileSync(k,'utf8');
const d=JSON.parse(read(lean?'course.json':'iam_study.json')),html=read('index.html');
const dataset=html.match(/<script [^>]+application\/json[^>]*>(.*?)<\/script>/s)[1];
assert.deepEqual(JSON.parse(dataset),d);
let src=lean?read('app.js').replace('save();show("Home");','globalThis.evaluate=(expr)=>eval(expr);save();show("Home");'):html.split('</script><script>')[1].split('</script>')[0];
if(!lean)assert.equal(read('index.template.html').replace('__DATA__',dataset),html);
const qs=d.questions,ls=lean?d.lessons:d.modules.flatMap(m=>m.lessons);
assert.equal(new Set(qs.map(q=>q.id)).size,qs.length);
assert.equal(new Set(ls.map(l=>l.id)).size,ls.length);
for(const q of qs){
 assert(ls.some(l=>l.id===q.lesson));
 assert.equal(new Set(q.options).size,q.options.length);
 assert(q.options[q.answer]&&q.explanation);
 if(q.reasons)assert.equal(q.reasons.length,q.options.length)
}
const mem={},els={},get=id=>els[id]??={value:'',textContent:id==='dataset'?dataset:'',focus(){},scrollIntoView(){},events:{},addEventListener(t,fn){(this.events[t]??=[]).push(fn)},style:{},classList:{toggle(){}}};
let backup;
function boot(){
 const ctx=vm.createContext({document:{getElementById:get,addEventListener(){},createElement(){return {click(){}}}},
 window:{scrollTo(){},addEventListener(){}},localStorage:{getItem:k=>mem[k],setItem:(k,v)=>mem[k]=v},clearInterval(){},setInterval(){},setTimeout(){},confirm(){return true},alert(m){throw Error(m)},Blob,URL:{createObjectURL(b){backup=b;return 'blob:test'}},console,assert});
 vm.runInContext(src,ctx);
 return s=>lean?ctx.evaluate(s):vm.runInContext(s,ctx)
}
(async()=>{
 let ev=boot();
 for(const level of lean?["Y","G"]:["certificate","diploma"]){
  ev('setLevel("'+level+'");catalog();findStudy("a");dashboard();home();assert(root.innerHTML.includes("launch"))');
  const paths=ev('outcomeIndex()');
  assert.equal((paths.match(/data-learn="lesson"/g)||[]).length,lean?(level==='Y'?149:253):(level==='certificate'?27:58));
  for(const m of paths.matchAll(/data-value="([^"]+)"/g))assert(ev('currentList().some(l=>l.id==='+JSON.stringify(m[1])+')'));
  ev('currentList().forEach(l=>{reader(l.id);assert(root.innerHTML.includes("step-3"));assert.equal(resumeId(currentList()),l.id);for(let t of l.master||[])assert(root.innerHTML.includes(safe(t.title)))})');
 }
 assert.equal(d.reading.length,lean?25:40);
 assert(d.reading.every(r=>r.ids.every(id=>ls.some(l=>l.id===id))));
 assert.equal(new Set(ls.filter(l=>l.master).map(l=>lean?l.id:l.topic)).size,lean?62:58);
 ev('for(const [id,m] of Object.entries(models)) if(currentList().some(l=>l.id===id)){reader(id);assert(root.innerHTML.includes("projection"));for(let x=m[2];x<=m[3];x+=m[5])assert(!/NaN|Infinity|undefined/.test(readModel(id,x)))}');
 const books=ls.flatMap(l=>(l.book||[]).map((b,j)=>({id:l.id,j,b})));
 assert.equal(books.length,77);
 for(const {id,j,b} of books){
  ev('home()');
  assert(ev('root.innerHTML.includes(safe('+JSON.stringify(b.title)+'))'));
  ev('root.events.click[0]({target:{closest(){return {dataset:{learn:"book",value:"'+id+':'+j+'"}}}}})');
  assert(ev('root.innerHTML.includes("reading-'+id+'-'+j+'")'));
  assert(ev('root.innerHTML.includes(safe('+JSON.stringify(b.answer)+'))'));
 }
 assert.equal(qs.length,480);
 for(const q of qs.filter(x=>["Case-M1-D01", "Case-M1-D02", "Case-M1-D03", "Case-M1-D04", "Case-M1-D05", "Case-M1-D06", "Case-M1-D07", "Case-M1-D08", "Case-M1-L03", "Case-M12-D02", "Case-M2-D01", "Case-M2-D02", "Case-M2-D03", "Case-M2-D04", "Case-M2-D05", "Case-M3-D01", "Case-M3-D02", "Case-M3-D03", "Case-M3-D04", "Case-M3-D05", "Case-M3-D06", "Case-M3-D07", "Field-M1-D01-1", "Field-M1-D01-2", "Field-M1-D02-1", "Field-M1-D02-2", "Field-M1-D03-1", "Field-M1-D03-2", "Field-M1-D04-1", "Field-M1-D04-2", "Field-M1-D05-1", "Field-M1-D05-2", "Field-M1-D06-1", "Field-M1-D06-2", "Field-M1-D07-1", "Field-M1-D07-2", "Field-M1-D08-1", "Field-M1-D08-2", "Field-M10-D01-1", "Field-M10-D02-1", "Field-M11-D01-1", "Field-M11-D02-1", "Field-M12-D01-1", "Field-M12-D02-1", "Field-M2-D01-1", "Field-M2-D02-1", "Field-M2-D03-1", "Field-M2-D04-1", "Field-M2-D04-2", "Field-M2-D05-1", "Field-M3-D01-1", "Field-M3-D02-1", "Field-M3-D03-1", "Field-M3-D04-1", "Field-M3-D04-2", "Field-M3-D05-1", "Field-M3-D06-1", "Field-M3-D07-1", "Field-M4-D01-1", "Field-M4-D02-1", "Field-M4-D03-1", "Field-M5-D01-1", "Field-M5-D02-1", "Field-M5-D03-1", "Field-M5-D04-1", "Field-M6-D01-1", "Field-M6-D02-1", "Field-M6-D03-1", "Field-M6-D04-1", "Field-M6-D05-1", "Field-M6-D06-1", "Field-M6-D07-1", "Field-M6-D08-1", "Field-M6-D09-1", "Field-M6-D10-1", "Field-M7-D01-1", "Field-M7-D02-1", "Field-M7-D03-1", "Field-M7-D04-1", "Field-M8-D01-1", "Field-M8-D02-1", "Field-M8-D03-1", "Field-M8-D04-1", "Field-M8-D05-1", "Field-M8-D06-1", "Field-M8-D07-1", "Field-M8-D08-1", "Field-M8-D09-1", "Field-M9-D01-1", "Field-M9-D02-1", "M1-D01-Q1", "M1-D02-Q1", "M1-D03-Q1", "M1-D04-Q1", "M1-D05-Q1", "M1-D06-Q1", "M1-D07-Q1", "M1-D08-Q1", "M1-Q001", "M1-Q002", "M1-Q003", "M1-Q004", "M1-Q005", "M1-Q006", "M1-Q007", "M1-Q008", "M1-Q009", "M1-Q010", "M1-Q011", "M1-Q012", "M1-Q013", "M1-Q014", "M1-Q015", "M1-Q016", "M1-Q017", "M1-Q018", "M1-Q019", "M1-Q020", "M1-Q021", "M1-Q022", "M1-Q023", "M1-Q024", "M1-Q025", "M1-Q026", "M1-Q027", "M1-Q028", "M1-Q029", "M1-Q030", "M1-Q031", "M1-Q032", "M1-Q033", "M1-Q034", "M1-Q035", "M2-D01-Q1", "M2-D02-Q1", "M2-D03-Q1", "M2-D04-Q1", "M2-D05-Q1", "M2-Q001", "M2-Q002", "M2-Q003", "M2-Q004", "M2-Q005", "M2-Q006", "M2-Q007", "M2-Q008", "M2-Q009", "M2-Q010", "M2-Q011", "M2-Q012", "M2-Q013", "M2-Q014", "M2-Q015", "M2-Q016", "M2-Q017", "M2-Q018", "M2-Q019", "M2-Q020", "M2-Q021", "M3-D01-Q1", "M3-D02-Q1", "M3-D03-Q1", "M3-D04-Q1", "M3-D05-Q1", "M3-D06-Q1", "M3-D07-Q1", "M3-Q001", "M3-Q002", "M3-Q003", "M3-Q004", "M3-Q005", "M3-Q006", "M3-Q007", "M3-Q008", "M3-Q009", "M3-Q010", "M3-Q011", "M3-Q012", "M3-Q013", "M3-Q014", "M3-Q015", "M3-Q016", "M3-Q017", "M3-Q018", "M3-Q019", "M3-Q020", "M3-Q021", "M3-Q022", "M3-Q023", "M3-Q024", "M3-Q025", "M3-Q026", "M3-Q027", "Trace-101-A", "Trace-101-B", "Trace-101-C"].includes(x.id))){
  assert.equal(q.reasons.length,q.options.length);
  const c=ev('contrast('+JSON.stringify(q)+')');
  q.reasons.forEach((v,j)=>{if(j!==q.answer)assert(c.includes(ev('safe('+JSON.stringify(v)+')')))});
 }
 const focus=lean?'M10':'M2-L04';
 ev('reader("'+focus+'")');
 ev('root.events.input[0]({target:{id:"study-note",value:"<test>"}})');
 ev('root.events.input[0]({target:{id:"whatif",dataset:{model:"'+focus+'"},value:"16"}})');
 assert(ev('$("projection").innerHTML.includes("'+(lean?'1.33':'Shortfall')+'")'));
 ev('root.events.click[0]({target:{closest(){return {dataset:{learn:"star",value:"'+focus+'"}}}}})');
 ev=boot();
 ev('assert.equal(resumeId(currentList()),"'+focus+'");assert(S.bookmarks["'+focus+'"]);reader("'+focus+'");assert(root.innerHTML.includes("&lt;test&gt;"))');
 ev('S.notes={sample:"test"};S.bookmarks={sample:true};S.large=true;save()');
 const drills=ls.flatMap(l=>l.drills||[]);
 assert.equal(drills.length,10);
 for(const l of ls.filter(l=>l.drills)){
   ev(lean?`openLesson("${l.id}")`:'openModule("M6")');
   for(const c of l.drills)assert(ev('root.innerHTML').includes(c.title));
 }
 assert.equal(qs.filter(q=>q.id.startsWith("Transfer-")).length,10);
 for(const p of (lean?['Home','Courses','Practice','Exams','Labs','Cards','Formulas','History','Sources']:['Home','Syllabus','Practice','Mock exam','Flashcards','History','Sources']))ev('show("'+p+'")');
 ev(lean?'D.lessons.forEach(l=>{openLesson(l.id);assert(root.innerHTML.includes("Cas de synthèse"))})':'modules().forEach(m=>{openModule(m.id);assert(root.innerHTML.includes("Decision exercise"))})');
 if(lean)ev('Object.values(calcDefs).forEach(c=>assert(c.run(Object.fromEntries(c.fields.map(([k,t,v])=>[k,v])))))');
 ev(lean?'startPractice("","all","","all","D01")':'lessonQuiz("M1-L01")');
 ev('flag();answer(0);answer(1);assert.equal(S.answers[S.session.ids[0]].n,1);assert(S.marks[S.session.ids[0]]);finish(false);exportProgress()');
 let json=await backup.text();ev('S.answers={};save()');
 await ev('importProgress({text:async()=>'+JSON.stringify(json)+'})');
 assert.equal(ev('Object.keys(S.answers).length'),1);assert.equal(ev('S.session'),null);assert(ev('S.large&&S.notes.sample==="test"&&S.bookmarks.sample'));
 for(const [k,e] of Object.entries(d.exams)){
 const start=lean?'startExam("'+k+'")':'setLevel("'+k+'");startExam()';
 ev(start);
 const session=ev('S.session');assert.equal(session.end-session.start,e.minutes*60000);
 const first=new Set(session.ids);
 assert.equal(first.size,session.ids.length);
 for(const id of first)assert.equal(session.order[id].length,qs.find(q=>q.id===id).options.length);
 if(k.startsWith('cssc'))assert(qs.some(q=>first.has(q.id)&&q.options.length===2));
 ev('flag();move(1);move(-1);save()');ev=boot();
 assert.equal(ev('S.session.end'),session.end);
 ev('for(const id of S.session.ids)S.session.answers[id]='+ (lean?'byId':'qm')+'[id].answer;finish(false)');
 const r=ev('S.history[0]');assert.equal(r.total,r.correct);assert.equal(r.ids.length,r.total+(e.extra||0));
 for(const [p,n] of Object.entries(e.weights))assert.equal(r.counts[p].total,n);
 if(!lean)assert(r.pass);
 ev(start);const overlap=ev('S.session.ids').filter(x=>first.has(x)).length;
 ev('S.session.end=Date.now()-1;answer(0);assert(S.history[0].timed);assert.equal(S.history[0].correct,0)');
 console.log(k,r.total,'scored;',r.ids.length,'drawn;',overlap,'repeated on next draw');
 }
 if(!lean)ev('setLevel("diploma");startExam();let n=0;for(let id of S.session.ids)if(qm[id].module!=="M12"||n++<2)S.session.answers[id]=qm[id].answer;finish(false);assert(!S.history[0].pass);assert.equal(S.history[0].correct,67)');
 else ev('$("extra-yellow").checked=true;startExam("yellow");assert.equal(S.session.end-S.session.start,150*60000);abandon();$("extra-green").checked=true;startExam("green");assert.equal(S.session.end-S.session.start,225*60000);abandon()');
 ev('exportProgress()');json=await backup.text();ev('S.history=[]');await ev('importProgress({text:async()=>'+JSON.stringify(json)+'})');
 ev=boot();assert.equal(ev('S.history.length'),lean?12:5);
 console.log('PASS',ls.length,qs.length);
})().catch(err=>{console.error(err);process.exitCode=1});
