import fs from 'node:fs';
const ID='1IFC2DnsP6_4mmy7uA76qCl4f3-SisPxRGg0Gq6nOQM8', GID='1138861653';
const txt=await (await fetch(`https://docs.google.com/spreadsheets/d/${ID}/export?format=csv&gid=${GID}`)).text();
function parse(s){const rows=[];let r=[],f='',q=false;for(let i=0;i<s.length;i++){const c=s[i];
 if(q){if(c=='"'){if(s[i+1]=='"'){f+='"';i++}else q=false}else f+=c}
 else if(c=='"')q=true;else if(c==','){r.push(f);f=''}else if(c=='\n'){r.push(f);rows.push(r);r=[];f=''}else if(c!='\r')f+=c}
 if(f||r.length){r.push(f);rows.push(r)}return rows}
const rows=parse(txt).slice(7).filter(r=>r[1]&&r[1].trim());
const vis=rows.filter(r=>/^s[ií]$/i.test((r[21]||'').trim()));
const all=rows.map(r=>({parent:r[0].trim(),sku:r[1].trim(),variante:r[2].trim(),nombre:r[3].trim(),cat:r[4].trim(),tipo:r[5].trim(),marca:r[10].trim(),contenido:r[11].trim(),vis:/^s[ií]$/i.test((r[21]||'').trim()),foto:(r[13]||'').trim()}));
fs.writeFileSync('rows.json',JSON.stringify(all));
const isHead=p=>!p.variante&&p.parent.toUpperCase()===p.sku.toUpperCase();
const by={};for(const p of all.filter(p=>p.vis&&p.foto)){(by[p.parent.toUpperCase()]??=[]).push(p)}
const groups=[];
for(const [k,m] of Object.entries(by)){
  if(/^(SEMICH|SEMIKN)/.test(k)) continue;
  const opts=m.filter(p=>!isHead(p)); if(opts.length<2) continue;
  const head=all.find(p=>p.sku.toUpperCase()===k&&isHead(p));
  groups.push({parent:k,cat:opts[0].cat.trim(),n:opts.length,titulo:head?head.nombre:opts[0].nombre,tipo:opts[0].tipo,marca:opts[0].marca,ej:opts.slice(0,4).map(o=>o.variante||o.sku)});
}
groups.sort((a,b)=>a.cat.localeCompare(b.cat)||b.n-a.n);
fs.writeFileSync('groups.json',JSON.stringify(groups));
console.log('grupos con selector',groups.length,'opciones',groups.reduce((a,g)=>a+g.n,0));
for(const g of groups) console.log([g.cat.padEnd(16),g.parent.padEnd(11),String(g.n).padStart(3),g.titulo.slice(0,48).padEnd(48),g.tipo.slice(0,14),g.ej.join('/')].join(' | '));
