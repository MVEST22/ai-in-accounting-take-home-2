const app = document.querySelector('#app');
const get = async file => {
  const response = await fetch('data/' + file);
  if (!response.ok) throw new Error('Dataset unavailable');
  return response.json();
};
const fmt = n => n.toLocaleString('en-US',{maximumFractionDigits:2});
const back = '<a class="back" href="#cases">← Practice exams</a>';
let exams, ledger;
function home(){
  app.innerHTML = '<section class="hero"><div><small class="eyebrow">Data Analytics in Accounting</small><h1>Practice studio</h1><p>Work through exam cases in Excel and SQL, then check your results against the course data.</p><a class="pill" href="#exam-0">Start the journal case →</a></div><aside class="paper"><small>Journal extract · JE 2033520</small><div><span>GL account</span><span>Amount</span></div><div><span>76930</span><span>36.90</span></div><div><span>11845</span><span>−36.90</span></div><div><strong>Net posting</strong><strong>0.00</strong></div></aside></section><h2 class="section">Practice exams</h2><section class="grid">'+exams.map((e,i)=>'<article class="card"><small>'+e.topic+'</small><h3>'+e.name+'</h3><p>'+e.desc+'</p><a class="link" href="#exam-'+i+'">Open exam · 4 questions →</a></article>').join('')+'</section><section class="panel"><small>Accounting controls</small><h3>Would your lookup pass an audit?</h3><p>Compare two preparer lookups on the original journal and inspect the entries where the evidence differs.</p><a href="#lab">Open lookup lab →</a></section>';
}
function exam(i){
 const e=exams[i];
 app.innerHTML=back+'<div><small>'+e.topic+'</small><h1>'+e.name+'</h1><p>'+e.desc+' Download the dataset, work in your own spreadsheet or SQL editor, then enter your numerical answers.</p><a class="pill" href="data/'+e.file+'" download>Download '+e.file+'</a></div><form>'+e.questions.map(([q],j)=>'<section class="panel"><small>Question '+(j+1)+' / 4</small><p><label for="q'+j+'">'+q+'</label></p><input required inputmode="decimal" id="q'+j+'" placeholder="Numerical answer"><p class="feedback" id="f'+j+'"></p></section>').join('')+'<button>Check exam</button> <strong role="status"></strong></form>';
 app.querySelector('form').onsubmit=event=>{
 event.preventDefault();let score=0;
 e.questions.forEach(([,answer,method],j)=>{
 const raw=document.querySelector('#q'+j).value.trim();
 const valid=/^-?(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?$/.test(raw);
 const ok=valid && Math.abs(Number(raw.replaceAll(',',''))-answer)<0.000001;
 if(ok) score++;
 document.querySelector('#f'+j).textContent=(ok?'Correct. ':'Expected '+fmt(answer)+'. ')+method;
 });app.querySelector('[role=status]').textContent=score+' of 4 correct';
 };
}
function lab(){
 app.innerHTML=back+'<div><small>Accounting controls · Hotel journal</small><h1>Preparer lookup lab</h1><p>Attribute each journal line to its preparer. Change the lookup key and inspect what happens to the supporting evidence.</p><a href="data/journal.xlsx" download>Download the source workbook</a></div><section class="panel"><label>Lookup key<select id="key"><option value="single">PreparerID · first matching row</option><option value="both">PreparerID + BusinessUnitID</option></select></label><div id="evidence" aria-live="polite"></div></section>';
 const key=document.querySelector('#key');
 function run(){
 const single=key.value==='single';let wrong=0,unsupported=0,unresolved=0;
 const exceptions=[];
 for(const [row,je,id,unit] of ledger.lines){
 const correct=ledger.lookup.find(([p,b])=>p===id && b===unit)?.[2];
 const assigned=single?ledger.lookup.find(([p])=>p===id)?.[2]:correct;
 if(!assigned) unresolved++;else if(!correct) unsupported++;else if(correct!==assigned) wrong++;
 if(!assigned || assigned!==correct) exceptions.push([row,je,id,unit,assigned||'Unresolved',correct||'No matching pair']);
 }
 const stats=[[wrong,'Wrong preparer'],[unsupported,'Unsupported assignment'],[unresolved,'Unresolved lines']];
 const debits=ledger.lines.reduce((s,r)=>s+Math.max(0,r[4]),0);
 document.querySelector('#evidence').innerHTML='<p>Both methods retain '+ledger.lines.length+' lines and $'+fmt(debits)+' in debits.</p><div class="stats">'+stats.map(([n,title])=>'<div><strong>'+n+'</strong>'+title+'</div>').join('')+'</div><p>'+(single?'A first-match lookup returns a name even when the business unit differs. Inspect the source rows below, then try the two-field key.':'The two-field key leaves unmatched pairs visible for follow-up. The master data cannot support a preparer assignment for those lines.')+'</p><h3>Exception sample</h3><p>First '+Math.min(8,exceptions.length)+' of '+exceptions.length+' exceptions in worksheet order.</p><div class="scroll"><table><thead><tr>'+['Excel row','Journal','Preparer ID','Unit','Assigned','Source evidence'].map(s=>'<th>'+s+'</th>').join('')+'</tr></thead><tbody>'+exceptions.slice(0,8).map(r=>'<tr>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
 }
 key.onchange=run;run();
}
function render(){
 const route=location.hash.slice(1);
 if(route==='lab') lab();
 else if(/^exam-[0-2]$/.test(route)) exam(Number(route.slice(5)));
 else home();
 window.scrollTo(0,0);
}
try{[exams,ledger]=await Promise.all([get('exams.json'),get('journal.json')]);render();window.addEventListener('hashchange',()=>{render();app.focus()});}
catch{app.textContent='The course data could not be loaded. Reload this page to try again.';}
