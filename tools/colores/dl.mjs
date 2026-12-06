import fs from 'node:fs'; import path from 'node:path';
const all=JSON.parse(fs.readFileSync('rows.json'));const groups=JSON.parse(fs.readFileSync('groups.json'));
const TARGET=new Set(groups.filter(g=>['SEMIPERMANENTES','ACRILICOS','GEL'].includes(g.cat.trim().toUpperCase().replace(/ +$/,''))||/^GLITT/.test(g.parent)).map(g=>g.parent));
const items=all.filter(p=>p.vis&&p.foto&&TARGET.has(p.parent.toUpperCase())&&!(p.variante===''&&p.parent.toUpperCase()===p.sku.toUpperCase()));
let k=0,ok=0;
async function dl(o){const m=o.foto.match(/\/fotos\/(.+)\.jpe?g$/i);const u=o.foto.replace(/\/fotos\/(.+)\.jpe?g$/i,'/fotos/web400/$1.webp');const d=path.join('w400',m[1]+'.webp');o.file=d;
 if(fs.existsSync(d)){ok++;return}
 for(let t=0;t<5;t++){try{const r=await fetch(u);if(r.ok){fs.mkdirSync(path.dirname(d),{recursive:true});fs.writeFileSync(d,Buffer.from(await r.arrayBuffer()));ok++;return}}catch{}await new Promise(x=>setTimeout(x,500))}}
await Promise.all([0,1,2,3,4,5].map(async()=>{while(k<items.length)await dl(items[k++])}));
fs.writeFileSync('target.json',JSON.stringify(items));
const by={};for(const i of items)by[i.parent]=(by[i.parent]||0)+1;
console.log('grupos',TARGET.size,'variantes',items.length,'bajadas',ok);console.log(JSON.stringify(by));
