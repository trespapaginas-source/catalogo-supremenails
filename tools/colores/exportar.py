"""Genera colores.json (raíz del repo) a partir de colores_v2.json, aplicando encima las correcciones a mano de correcciones.json.
Uso:  python3 -I exportar.py ../../colores.json
correcciones.json (opcional, al lado de este archivo):  {"ACRI028-COL071": {"c": "#F7F7F5"}, "SEMI019-02": {"c": "#111111", "fx": "glitter"}}
Las correcciones ganan siempre sobre lo calculado, así un nuevo cálculo no las pisa."""
import json,sys,os,re
HEX=re.compile(r'^#[0-9a-fA-F]{6}$')
C=json.load(open('colores_v2.json'))
corr=json.load(open('correcciones.json')) if os.path.exists('correcciones.json') else {}
out={}
for sku,e in sorted(C.items()):
    r={'c':e['c']}
    for k in ('c2','c3'):
        if e.get(k): r[k]=e[k]
    if e.get('fx'): r['fx']=e['fx']
    if e.get('etiqueta'): r['n']=e['etiqueta']
    if e.get('rotulo'): r['l']=e['rotulo']        # nombre a mostrar bajo el círculo (variantes con nombre de diseño)
    out[sku]=r
for sku,v in corr.items():
    if not HEX.match(v.get('c','')): print('correccion ignorada (color no válido):',sku); continue
    base=out.get(sku,{}); base.update({k:x for k,x in v.items() if x not in (None,'')}); out[sku]=base
json.dump({'version':1,'colores':out},open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(out),'colores escritos en',sys.argv[1],'(',len(corr),'correcciones )')
