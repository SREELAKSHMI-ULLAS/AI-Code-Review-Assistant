const $=id=>document.getElementById(id);
let latestResult=null;
const esc=value=>String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
$("fileInput").addEventListener("change",async e=>{
  const file=e.target.files[0]; if(!file)return;
  if(!file.name.toLowerCase().endsWith(".py")){alert("Please choose a .py file.");return;}
  $("code").value=await file.text(); $("filename").value=file.name;
});
$("reviewBtn").addEventListener("click",async()=>{
  const code=$("code").value, filename=$("filename").value.trim()||"submitted_code.py";
  if(!code.trim()){alert("Paste or upload Python code first.");return;}
  if(!filename.endsWith(".py")){alert("Filename must end in .py.");return;}
  const btn=$("reviewBtn");btn.disabled=true;btn.textContent="Analyzing…";
  $("resultSubtitle").textContent="Analysis in progress";
  try{
    const response=await fetch("/api/review",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({code,filename,use_ai:$("useAI").checked})});
    const data=await response.json();if(!response.ok)throw new Error(data.detail||"Review failed");
    latestResult=data;render(data);
  }catch(err){$("resultSubtitle").textContent="Review failed";alert(err.message);}
  finally{btn.disabled=false;btn.textContent="✦ Analyze code";}
});
function render(data){
  $("empty").hidden=true;$("resultsContent").hidden=false;$("downloadBtn").disabled=false;
  $("resultSubtitle").textContent=data.filename;$("score").textContent=data.score;$("summary").textContent=data.summary;
  $("findingCount").textContent=`${data.findings.length} issue${data.findings.length===1?"":"s"}`;
  $("aiBox").hidden=!data.ai_review;$("aiText").textContent=data.ai_review||"";
  const container=$("findings");container.innerHTML="";
  if(!data.findings.length){container.innerHTML='<div class="finding"><h3>No static findings detected</h3><p>This is not a guarantee that the code is correct or secure. Add tests and review the code manually.</p></div>';return;}
  for(const f of data.findings){
    const div=document.createElement("article");div.className="finding";
    div.innerHTML=`<div class="finding-top"><span class="severity ${esc(f.severity)}">${esc(f.severity.toUpperCase())}</span><h3>${esc(f.title)}</h3></div><p>${esc(f.message)}</p><p class="suggestion">Suggestion: ${esc(f.suggestion)}</p><div class="meta">${esc(f.tool)} · Line ${esc(f.line??"N/A")}</div>`;
    container.appendChild(div);
  }
}
$("downloadBtn").addEventListener("click",async()=>{
  if(!latestResult)return;
  try{
    const response=await fetch("/api/report",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({result:latestResult})});
    if(!response.ok)throw new Error("Could not generate report");
    const blob=await response.blob(),url=URL.createObjectURL(blob),a=document.createElement("a");
    a.href=url;a.download="code-review-report.md";a.click();URL.revokeObjectURL(url);
  }catch(e){alert(e.message);}
});
