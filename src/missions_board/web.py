"""Trilingual page for ARA 1494 (EN default, PT, ES) — kanban mission board."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1494 — Future Missions Board</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#312e81,transparent),radial-gradient(820px 520px at 112% 112%,#1e1b4b,transparent),#070818;color:#eef2ff}
.wrap{max-width:1240px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(165,180,252,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#c7d2fe;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#818cf8,#c084fc);color:#141233}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;line-height:1.05}.sub{color:#b9c2f5;max-width:760px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(170px,100%),1fr));gap:14px;margin:22px 0}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(165,180,252,.28);border-radius:22px;padding:16px;backdrop-filter:blur(14px);min-width:0}
.kpi b{font-size:clamp(24px,4vw,34px);display:block;overflow-wrap:anywhere}.kpi span{color:#a5b4fc;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(165,180,252,.28);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.board{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(215px,100%),1fr));gap:14px;margin-top:16px;align-items:start}
.col{background:rgba(10,12,40,.55);border:1px solid rgba(165,180,252,.22);border-top:5px solid #818cf8;border-radius:20px;padding:14px;min-width:0}
.col[data-s="concept"]{border-top-color:#64748b}.col[data-s="funded"]{border-top-color:#38bdf8}
.col[data-s="building"]{border-top-color:#818cf8}.col[data-s="testing"]{border-top-color:#c084fc}
.col[data-s="ready"]{border-top-color:#34d399}
.col h3{margin:2px 0 12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;font-size:15px;text-transform:uppercase;letter-spacing:.06em}
.badge{background:rgba(129,140,248,.25);border:1px solid rgba(165,180,252,.5);border-radius:999px;padding:2px 10px;font-size:13px}
.mcard{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:13px;margin-bottom:10px;cursor:pointer;overflow-wrap:anywhere}
.mcard:hover{border-color:#818cf8}.mcard.sel{border-color:#c084fc;box-shadow:0 0 0 2px rgba(192,132,252,.45)}
.mcard strong{display:block;line-height:1.3}.mcard small{color:#b9c2f5;display:block;margin-top:5px;line-height:1.45}
.bar{height:8px;border-radius:99px;background:rgba(255,255,255,.14);margin-top:10px;overflow:hidden}
.bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#818cf8,#c084fc)}
.bar i.low{background:linear-gradient(90deg,#f59e0b,#ef4444)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:11px 14px;border-radius:14px;background:rgba(255,255,255,.06);margin-top:9px;overflow-wrap:anywhere}
.alert{border-left:5px solid #f59e0b}.alert.overdue{border-left-color:#ef4444}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(165,180,252,.4);background:#080a26;color:#eef2ff;padding:14px;font-family:monospace}
input[type="search"]{width:100%;max-width:420px;border-radius:999px;border:1px solid rgba(165,180,252,.4);background:rgba(255,255,255,.07);color:#eef2ff;padding:11px 18px}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#818cf8,#c084fc);color:#141233;cursor:pointer;margin-top:12px}
.note{color:#aeb9f2;font-size:14px;line-height:1.55;margin-top:14px;overflow-wrap:anywhere}
.bigconf{font-size:clamp(36px,6vw,54px);font-weight:800}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1494 · #818cf8</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="total"></span><b id="k-total">–</b></div>
<div class="kpi"><span data-i18n="avgconf"></span><b id="k-avg">–</b></div>
<div class="kpi"><span data-i18n="nextlaunch"></span><b id="k-next">–</b></div>
<div class="kpi"><span data-i18n="alertcount"></span><b id="k-alerts">–</b></div></div>
<section class="card"><h2 data-i18n="board"></h2><p class="note" data-i18n="boardhint"></p>
<input type="search" id="search"><div class="board" id="board"></div></section>
<div class="grid">
<section class="card"><h2 data-i18n="detail"></h2><div id="detail"></div></section>
<section class="card"><h2 data-i18n="alerts"></h2><div id="alertlist"></div>
<h2 data-i18n="upcoming"></h2><div id="upcoming"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="trytitle"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Future Missions Board",subtitle:"An honest kanban board of future missions — concept to ready, with counts, next launches, mean confidence and status notes that do not hide the hard parts. Private and offline.",board:"Mission board columns",boardhint:"Click a mission card for its honest status note. Search filters every column.",total:"Missions",avgconf:"Mean confidence",nextlaunch:"Next launch",alertcount:"Honest alerts",alerts:"Honest alerts",detail:"Mission detail",confidence:"confidence",launchlabel:"Launch",targetlabel:"Target",agencylabel:"Program",notelabel:"Honest status note",dayslabel:"days from reference date",nonote:"No status note recorded — that itself is a warning.",allclear:"No alerts: every mission has a note, a future date and confidence at or above the floor.",trytitle:"Board your missions",tryhint:"Paste JSON like the example ({\\"missions\\":[...]}) and rebuild the board locally.",analyze:"Rebuild board",okmsg:"Board updated.",errmsg:"Invalid JSON or missions.",limits:"Honest limits: a local board of missions you provide, with fictional demo data. Confidence is whatever you record — this tool surfaces overdue dates, low confidence and missing notes, but it does not verify any real space agency schedule.",concept:"Concept",funded:"Funded",building:"Building",testing:"Testing",ready:"Ready",overdue:"Overdue date",lowconf:"Low confidence",missingnote:"Missing status note",soonlow:"Launching soon, low confidence",searchph:"Search missions or targets…",upcoming:"Next launches"},
pt:{title:"Quadro de Missões Futuras",subtitle:"Um quadro kanban honesto de missões futuras — do conceito ao pronto, com contagens, próximos lançamentos, confiança média e notas de status que não escondem as partes difíceis. Privado e offline.",board:"Colunas do quadro de missões",boardhint:"Clique num cartão de missão para ver a nota honesta de status. A busca filtra todas as colunas.",total:"Missões",avgconf:"Confiança média",nextlaunch:"Próximo lançamento",alertcount:"Alertas honestos",alerts:"Alertas honestos",detail:"Detalhe da missão",confidence:"confiança",launchlabel:"Lançamento",targetlabel:"Destino",agencylabel:"Programa",notelabel:"Nota honesta de status",dayslabel:"dias a partir da data de referência",nonote:"Nenhuma nota de status registrada — isso por si só é um aviso.",allclear:"Sem alertas: toda missão tem nota, data futura e confiança no piso ou acima dele.",trytitle:"Monte seu quadro de missões",tryhint:"Cole JSON como o exemplo ({\\"missions\\":[...]}) e reconstrua o quadro localmente.",analyze:"Reconstruir quadro",okmsg:"Quadro atualizado.",errmsg:"JSON ou missões inválidos.",limits:"Limites honestos: quadro local das missões que você fornece, com dados fictícios na demo. A confiança é o que você registra — esta ferramenta expõe datas vencidas, confiança baixa e notas faltantes, mas não verifica o cronograma de nenhuma agência espacial real.",concept:"Conceito",funded:"Financiada",building:"Construindo",testing:"Testando",ready:"Pronta",overdue:"Data vencida",lowconf:"Confiança baixa",missingnote:"Nota de status faltante",soonlow:"Lança em breve, confiança baixa",searchph:"Buscar missões ou destinos…",upcoming:"Próximos lançamentos"},
es:{title:"Tablero de Misiones Futuras",subtitle:"Un tablero kanban honesto de misiones futuras — del concepto a lista, con conteos, próximos lanzamientos, confianza media y notas de estado que no esconden las partes difíciles. Privado y sin conexión.",board:"Columnas del tablero de misiones",boardhint:"Haz clic en una tarjeta de misión para ver su nota honesta de estado. La búsqueda filtra todas las columnas.",total:"Misiones",avgconf:"Confianza media",nextlaunch:"Próximo lanzamiento",alertcount:"Alertas honestas",alerts:"Alertas honestas",detail:"Detalle de la misión",confidence:"confianza",launchlabel:"Lanzamiento",targetlabel:"Destino",agencylabel:"Programa",notelabel:"Nota honesta de estado",dayslabel:"días desde la fecha de referencia",nonote:"Sin nota de estado registrada — eso ya es una advertencia.",allclear:"Sin alertas: cada misión tiene nota, fecha futura y confianza en el mínimo o por encima.",trytitle:"Arma tu tablero de misiones",tryhint:"Pega JSON como el ejemplo ({\\"missions\\":[...]}) y reconstruye el tablero localmente.",analyze:"Reconstruir tablero",okmsg:"Tablero actualizado.",errmsg:"JSON o misiones no válidos.",limits:"Límites honestos: tablero local de las misiones que aportas, con datos ficticios en la demo. La confianza es lo que registras — esta herramienta expone fechas vencidas, confianza baja y notas faltantes, pero no verifica el cronograma de ninguna agencia espacial real.",concept:"Concepto",funded:"Financiada",building:"Construyendo",testing:"Probando",ready:"Lista",overdue:"Fecha vencida",lowconf:"Confianza baja",missingnote:"Nota de estado faltante",soonlow:"Lanza pronto, confianza baja",searchph:"Buscar misiones o destinos…",upcoming:"Próximos lanzamientos"}};
let lang=localStorage.getItem("ara1494-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=null;
const KIND={overdue:"overdue",low_confidence:"lowconf",missing_note:"missingnote",soon_low_confidence:"soonlow"};
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 document.getElementById("search").placeholder=I18N[lang].searchph;
 if(data)render();}
function card(m,t){const low=m.confidence<50?" low":"";
 return '<article class="mcard'+(sel===m.name?" sel":"")+'" data-name="'+esc(m.name)+'"><strong>'+esc(m.name)+'</strong>'
 +'<small>'+esc(m.target)+' · '+esc(m.launch)+'</small>'
 +'<div class="bar"><i class="'+low.trim()+'" style="width:'+m.confidence+'%"></i></div>'
 +'<small>'+m.confidence.toFixed(0)+'% '+t.confidence+' · '+m.days_until+' '+t.dayslabel+'</small></article>';}
function render(){const d=data,t=I18N[lang],q=document.getElementById("search").value.trim().toLowerCase();
 document.getElementById("k-total").textContent=d.total;
 document.getElementById("k-avg").textContent=d.avg_confidence.toFixed(0)+"%";
 document.getElementById("k-next").textContent=d.next_launch?d.next_launch.launch:"—";
 document.getElementById("k-alerts").textContent=d.alert_count;
 document.getElementById("board").innerHTML=d.statuses.map(s=>{
  const list=d.columns[s].filter(m=>!q||(m.name+" "+m.target+" "+m.agency).toLowerCase().includes(q));
  return '<div class="col" data-s="'+s+'"><h3><span>'+t[s]+'</span><span class="badge">'+d.by_status[s]+'</span></h3>'
   +list.map(m=>card(m,t)).join("")+'</div>';}).join("");
 const m=d.missions.find(x=>x.name===sel)||d.next_launch||d.missions[0];
 if(m){sel=m.name;
  document.getElementById("detail").innerHTML='<div class="bigconf">'+m.confidence.toFixed(0)+'%</div>'
  +'<p class="note">'+t.confidence+'</p><h3>'+esc(m.name)+'</h3>'
  +'<div class="row"><span>'+t.launchlabel+'</span><strong>'+esc(m.launch)+' ('+m.days_until+' '+t.dayslabel+')</strong></div>'
  +'<div class="row"><span>'+t.targetlabel+'</span><strong>'+esc(m.target)+'</strong></div>'
  +'<div class="row"><span>'+t.agencylabel+'</span><strong>'+esc(m.agency)+'</strong></div>'
  +'<p class="note"><strong>'+t.notelabel+':</strong> '+(m.note?esc(m.note):t.nonote)+'</p>';}
 document.getElementById("alertlist").innerHTML=d.alerts.length?d.alerts.map(a=>
  '<div class="row alert '+(a.kind==="overdue"?"overdue":"")+'"><strong>'+esc(a.name)+'</strong><span>'+t[KIND[a.kind]]+'</span></div>').join("")
  :'<p class="note">'+t.allclear+'</p>';
 document.getElementById("upcoming").innerHTML=d.next_launches.map(m=>
  '<div class="row"><strong>'+esc(m.name)+'</strong><span>'+esc(m.launch)+' · '+m.days_until+' '+t.dayslabel+'</span></div>').join("");
 document.querySelectorAll("[data-name]").forEach(e=>e.onclick=()=>{sel=e.dataset.name;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1494-lang",lang);apply();});
document.getElementById("search").oninput=()=>{if(data)render();};
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/board",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=null; render(); document.getElementById("msg").textContent=I18N[lang].okmsg;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].errmsg;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({missions:[{name:"Harbor Station Module",target:"Low Earth orbit",agency:"Harbor Program",status:"ready",launch:"2027-01-20",confidence:92,note:"Flight unit accepted."}]},null,2);
apply();
</script></body></html>
"""
