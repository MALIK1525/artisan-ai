const $ = s => document.querySelector(s);
let artists=[], current=null;
async function json(p,o){const r=await fetch(p,o);if(!r.ok)throw new Error(p);return r.json()}
async function init(){
 artists=await json('/api/artists');
 $('#artists').innerHTML=artists.map(a=>`<button class="chip" data-id="${a.id}">${a.name}</button>`).join('');
 $('#artists').onclick=e=>{const b=e.target.closest('[data-id]');if(b)select(b.dataset.id)};
 $('#pigments').innerHTML=(await json('/api/pigments')).map(p=>`<div class="card"><h4>${p.name}</h4><p>${p.composition}</p><small>${p.note}</small></div>`).join('');
 $('#evidence').innerHTML=(await json('/api/evidence')).map(e=>`<li><span class="tag">${e.evidence_class}</span> ${e.claim}</li>`).join('');
 $('#run').onclick=run; select(artists[0].id);
}
async function select(id){
 current=artists.find(a=>a.id===id);
 const steps=await json('/api/techniques/'+id);
 $('#artistName').textContent=current.name+' · '+current.years;
 $('#artistSummary').textContent=current.summary;
 $('#source').href=current.source;
 $('#steps').innerHTML=steps.map(s=>`<li><b>${s.step}. ${s.name}</b> — ${s.detail}</li>`).join('');
}
async function run(){
 const res=await json('/api/simulate',{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({artist:current.id,strokes:Number($('#strokes').value||24)})});
 $('#simLabel').textContent=res.label;
 const c=$('#canvas'),ctx=c.getContext('2d');ctx.fillStyle='#f3ead8';ctx.fillRect(0,0,c.width,c.height);
 let i=0;function draw(){if(i>=res.strokes.length)return;const s=res.strokes[i++];
  ctx.save();ctx.translate(s.x,s.y);ctx.rotate(s.angle*Math.PI/180);
  ctx.strokeStyle=['#2f4f7f','#b4472e','#d8b23c','#3b3b3b'][s.phase%4];
  ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-18,0);ctx.lineTo(18,2);ctx.stroke();ctx.restore();requestAnimationFrame(draw)}draw();
}
init().catch(e=>{document.body.innerHTML='<p style="color:red">Failed to load API: '+e.message+'</p>'});
