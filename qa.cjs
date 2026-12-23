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
 if(fs.existsSync('figures.js'))vm.runInContext(read('figures.js'),ctx);
 vm.runInContext(src,ctx);
 return s=>lean?ctx.evaluate(s):vm.runInContext(s,ctx)
}
(async()=>{
 let ev=boot();
 if(!lean){
  ev('assert.equal(guidedUnits.length,135);assert.equal(new Set(guidedUnits.map(u=>u.id)).size,135);assert(D.modules.flatMap(m=>m.lessons).every(l=>guidedById[l.id]&&IAM_GUIDED_INTROS[l.topic]));show("Guided");assert(root.innerHTML.includes("0/135"));guidedRender("F01",2);guidedAction("answer","F01:0");guidedAction("done","F01");assert(!guidedDone("F01"));guidedAction("answer","F01:1");guidedAction("done","F01");assert(guidedDone("F01"));assert.equal(guidedNext().id,"F02");for(const l of Object.values(guidedLessons)){reader(l.id);assert(root.innerHTML.includes("Revenir au parcours guidé"));guidedPages(l.id).forEach((p,i)=>{guidedRender(l.id,i);assert(root.innerHTML.includes(E(p[0])))})}guidedRender("M1-L01",guidedPages("M1-L01").length-1);guidedAction("done","M1-L01");assert(!guidedDone("M1-L01"));guidedAction("quiz","M1-L01");assert(S.session.ids.every(id=>qm[id].lesson==="M1-L01"));for(let id of S.session.ids)record(id,true);S.session=null;guidedAction("done","M1-L01");assert(guidedDone("M1-L01"));assert(S.read["M1-L01"]);guidedAction("certificate");assert.equal(S.level,"certificate");guidedAction("quiz","M7-L01");assert.equal(S.level,"diploma");assert(S.session.ids.every(id=>qm[id].lesson==="M7-L01"));S=fresh();save();show("Home")');
 }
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
 for(const q of qs.filter(x=>["Case-M1-D01", "Case-M1-D02", "Case-M1-D03", "Case-M1-D04", "Case-M1-D05", "Case-M1-D06", "Case-M1-D07", "Case-M1-D08", "Case-M1-L03", "Case-M10-D01", "Case-M10-D02", "Case-M11-D01", "Case-M11-D02", "Case-M12-D01", "Case-M12-D02", "Case-M2-D01", "Case-M2-D02", "Case-M2-D03", "Case-M2-D04", "Case-M2-D05", "Case-M3-D01", "Case-M3-D02", "Case-M3-D03", "Case-M3-D04", "Case-M3-D05", "Case-M3-D06", "Case-M3-D07", "Case-M4-D01", "Case-M4-D02", "Case-M4-D03", "Case-M5-D01", "Case-M5-D02", "Case-M5-D03", "Case-M5-D04", "Case-M6-D01", "Case-M6-D02", "Case-M6-D03", "Case-M6-D04", "Case-M6-D05", "Case-M6-D06", "Case-M6-D07", "Case-M6-D08", "Case-M6-D09", "Case-M6-D10", "Case-M7-D01", "Case-M7-D02", "Case-M7-D03", "Case-M7-D04", "Case-M8-D01", "Case-M8-D02", "Case-M8-D03", "Case-M8-D04", "Case-M8-D05", "Case-M8-D06", "Case-M8-D07", "Case-M8-D08", "Case-M8-D09", "Case-M9-D01", "Case-M9-D02", "Field-M1-D01-1", "Field-M1-D01-2", "Field-M1-D02-1", "Field-M1-D02-2", "Field-M1-D03-1", "Field-M1-D03-2", "Field-M1-D04-1", "Field-M1-D04-2", "Field-M1-D05-1", "Field-M1-D05-2", "Field-M1-D06-1", "Field-M1-D06-2", "Field-M1-D07-1", "Field-M1-D07-2", "Field-M1-D08-1", "Field-M1-D08-2", "Field-M10-D01-1", "Field-M10-D01-2", "Field-M10-D02-1", "Field-M11-D01-1", "Field-M11-D01-2", "Field-M11-D02-1", "Field-M12-D01-1", "Field-M12-D01-2", "Field-M12-D02-1", "Field-M2-D01-1", "Field-M2-D02-1", "Field-M2-D03-1", "Field-M2-D04-1", "Field-M2-D04-2", "Field-M2-D05-1", "Field-M3-D01-1", "Field-M3-D02-1", "Field-M3-D03-1", "Field-M3-D04-1", "Field-M3-D04-2", "Field-M3-D05-1", "Field-M3-D06-1", "Field-M3-D07-1", "Field-M4-D01-1", "Field-M4-D02-1", "Field-M4-D02-2", "Field-M4-D03-1", "Field-M5-D01-1", "Field-M5-D02-1", "Field-M5-D02-2", "Field-M5-D03-1", "Field-M5-D04-1", "Field-M6-D01-1", "Field-M6-D02-1", "Field-M6-D03-1", "Field-M6-D04-1", "Field-M6-D05-1", "Field-M6-D05-2", "Field-M6-D06-1", "Field-M6-D07-1", "Field-M6-D08-1", "Field-M6-D09-1", "Field-M6-D10-1", "Field-M7-D01-1", "Field-M7-D02-1", "Field-M7-D02-2", "Field-M7-D03-1", "Field-M7-D04-1", "Field-M8-D01-1", "Field-M8-D02-1", "Field-M8-D02-2", "Field-M8-D03-1", "Field-M8-D04-1", "Field-M8-D05-1", "Field-M8-D06-1", "Field-M8-D07-1", "Field-M8-D08-1", "Field-M8-D09-1", "Field-M9-D01-1", "Field-M9-D02-1", "Field-M9-D02-2", "M1-D01-Q1", "M1-D02-Q1", "M1-D03-Q1", "M1-D04-Q1", "M1-D05-Q1", "M1-D06-Q1", "M1-D07-Q1", "M1-D08-Q1", "M1-Q001", "M1-Q002", "M1-Q003", "M1-Q004", "M1-Q005", "M1-Q006", "M1-Q007", "M1-Q008", "M1-Q009", "M1-Q010", "M1-Q011", "M1-Q012", "M1-Q013", "M1-Q014", "M1-Q015", "M1-Q016", "M1-Q017", "M1-Q018", "M1-Q019", "M1-Q020", "M1-Q021", "M1-Q022", "M1-Q023", "M1-Q024", "M1-Q025", "M1-Q026", "M1-Q027", "M1-Q028", "M1-Q029", "M1-Q030", "M1-Q031", "M1-Q032", "M1-Q033", "M1-Q034", "M1-Q035", "M10-D01-Q1", "M10-D02-Q1", "M10-Q001", "M10-Q002", "M10-Q003", "M10-Q004", "M10-Q005", "M10-Q006", "M10-Q007", "M10-Q008", "M10-Q009", "M10-Q010", "M10-Q011", "M10-Q012", "M10-Q013", "M11-D01-Q1", "M11-D02-Q1", "M11-Q001", "M11-Q002", "M11-Q003", "M11-Q004", "M11-Q005", "M11-Q006", "M11-Q007", "M11-Q008", "M11-Q009", "M11-Q010", "M11-Q011", "M11-Q012", "M11-Q013", "M11-Q014", "M11-Q015", "M11-Q016", "M12-D01-Q1", "M12-D02-Q1", "M12-Q001", "M12-Q002", "M12-Q003", "M12-Q004", "M12-Q005", "M12-Q006", "M12-Q007", "M12-Q008", "M12-Q009", "M12-Q010", "M12-Q011", "M12-Q012", "M12-Q013", "M12-Q014", "M12-Q015", "M12-Q016", "M12-Q017", "M2-D01-Q1", "M2-D02-Q1", "M2-D03-Q1", "M2-D04-Q1", "M2-D05-Q1", "M2-Q001", "M2-Q002", "M2-Q003", "M2-Q004", "M2-Q005", "M2-Q006", "M2-Q007", "M2-Q008", "M2-Q009", "M2-Q010", "M2-Q011", "M2-Q012", "M2-Q013", "M2-Q014", "M2-Q015", "M2-Q016", "M2-Q017", "M2-Q018", "M2-Q019", "M2-Q020", "M2-Q021", "M3-D01-Q1", "M3-D02-Q1", "M3-D03-Q1", "M3-D04-Q1", "M3-D05-Q1", "M3-D06-Q1", "M3-D07-Q1", "M3-Q001", "M3-Q002", "M3-Q003", "M3-Q004", "M3-Q005", "M3-Q006", "M3-Q007", "M3-Q008", "M3-Q009", "M3-Q010", "M3-Q011", "M3-Q012", "M3-Q013", "M3-Q014", "M3-Q015", "M3-Q016", "M3-Q017", "M3-Q018", "M3-Q019", "M3-Q020", "M3-Q021", "M3-Q022", "M3-Q023", "M3-Q024", "M3-Q025", "M3-Q026", "M3-Q027", "M4-D01-Q1", "M4-D02-Q1", "M4-D03-Q1", "M4-Q001", "M4-Q002", "M4-Q003", "M4-Q004", "M4-Q005", "M4-Q006", "M4-Q007", "M4-Q008", "M4-Q009", "M4-Q010", "M4-Q011", "M4-Q012", "M4-Q013", "M4-Q014", "M4-Q015", "M4-Q016", "M4-Q017", "M4-Q018", "M4-Q019", "M4-Q020", "M4-Q021", "M4-Q022", "M4-Q023", "M4-Q024", "M5-D01-Q1", "M5-D02-Q1", "M5-D03-Q1", "M5-D04-Q1", "M5-Q001", "M5-Q002", "M5-Q003", "M5-Q004", "M5-Q005", "M5-Q006", "M5-Q007", "M5-Q008", "M5-Q009", "M5-Q010", "M5-Q011", "M5-Q012", "M5-Q013", "M5-Q014", "M5-Q015", "M5-Q016", "M5-Q017", "M5-Q018", "M5-Q019", "M5-Q020", "M5-Q021", "M5-Q022", "M5-Q023", "M5-Q024", "M5-Q025", "M5-Q026", "M5-Q027", "M5-Q028", "M5-Q029", "M5-Q030", "M6-D01-Q1", "M6-D02-Q1", "M6-D03-Q1", "M6-D04-Q1", "M6-D05-Q1", "M6-D06-Q1", "M6-D07-Q1", "M6-D08-Q1", "M6-D09-Q1", "M6-D10-Q1", "M6-Q001", "M6-Q002", "M6-Q003", "M6-Q004", "M6-Q005", "M6-Q006", "M6-Q007", "M6-Q008", "M6-Q009", "M6-Q010", "M6-Q011", "M6-Q012", "M6-Q013", "M6-Q014", "M6-Q015", "M6-Q016", "M6-Q017", "M6-Q018", "M6-Q019", "M6-Q020", "M6-Q021", "M6-Q022", "M6-Q023", "M7-D01-Q1", "M7-D02-Q1", "M7-D03-Q1", "M7-D04-Q1", "M7-Q001", "M7-Q002", "M7-Q003", "M7-Q004", "M7-Q005", "M7-Q006", "M7-Q007", "M7-Q008", "M7-Q009", "M7-Q010", "M7-Q011", "M7-Q012", "M7-Q013", "M7-Q014", "M7-Q015", "M8-D01-Q1", "M8-D02-Q1", "M8-D03-Q1", "M8-D04-Q1", "M8-D05-Q1", "M8-D06-Q1", "M8-D07-Q1", "M8-D08-Q1", "M8-D09-Q1", "M8-Q001", "M8-Q002", "M8-Q003", "M8-Q004", "M8-Q005", "M8-Q006", "M8-Q007", "M8-Q008", "M8-Q009", "M8-Q010", "M8-Q011", "M8-Q012", "M8-Q013", "M8-Q014", "M8-Q015", "M8-Q016", "M8-Q017", "M8-Q018", "M8-Q019", "M8-Q020", "M8-Q021", "M8-Q022", "M8-Q023", "M8-Q024", "M8-Q025", "M8-Q026", "M8-Q027", "M8-Q028", "M8-Q029", "M8-Q030", "M8-Q031", "M8-Q032", "M8-Q033", "M8-Q034", "M8-Q035", "M8-Q036", "M8-Q037", "M8-Q038", "M8-Q039", "M9-D01-Q1", "M9-D02-Q1", "M9-Q001", "M9-Q002", "M9-Q003", "M9-Q004", "M9-Q005", "M9-Q006", "M9-Q007", "M9-Q008", "M9-Q009", "M9-Q010", "M9-Q011", "M9-Q012", "M9-Q013", "Trace-101-A", "Trace-101-B", "Trace-101-C", "Transfer-M6-D01-1", "Transfer-M6-D02-2", "Transfer-M6-D03-3", "Transfer-M6-D04-4", "Transfer-M6-D05-5", "Transfer-M6-D06-6", "Transfer-M6-D07-7", "Transfer-M6-D08-8", "Transfer-M6-D09-9", "Transfer-M6-D10-10"].includes(x.id))){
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
 ev(`for(const q of D.questions){
   for(let j=0;j<q.options.length;j++){
    S.answers={};
    ${lean?'makeSession([q],null,[])':'S.session=makeSession([q])'};
    assert.equal(new Set(S.session.order[q.id]).size,q.options.length);
    answer(j);
    assert.equal(S.answers[q.id].n,1);
    assert.equal(S.answers[q.id].c,Number(j===q.answer),q.id);
    assert(root.innerHTML.includes(safe(q.explanation)),q.id);
    answer((j+1)%q.options.length);
    assert.equal(S.answers[q.id].n,1);
   }
 }`);
 console.log('Verified every option and score',qs.reduce((s,q)=>s+q.options.length,0));
 console.log('PASS',ls.length,qs.length);
})().catch(err=>{console.error(err);process.exitCode=1});
