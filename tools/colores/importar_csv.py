"""Lee COLORES_VARIANTES_PROPUESTOS.csv (columna «Tu corrección (color)») y agrega esas filas a correcciones.json.
Uso:  python3 -I importar_csv.py ../../COLORES_VARIANTES_PROPUESTOS.csv"""
import csv,json,os,re,sys
HEX=re.compile(r'^#?[0-9a-fA-F]{6}$')
corr=json.load(open('correcciones.json')) if os.path.exists('correcciones.json') else {}
n=0
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'),delimiter=';'):
    v=(r.get('Tu corrección (color)') or '').strip()
    if not v: continue
    if not HEX.match(v): print('ignorado (no es un color #RRGGBB):',r['SKU'],v); continue
    corr.setdefault(r['SKU'],{})['c']=('#'+v.lstrip('#')).upper(); n+=1
json.dump(corr,open('correcciones.json','w',encoding='utf-8'),ensure_ascii=False,indent=1,sort_keys=True)
print(n,'correcciones agregadas;',len(corr),'en total')
