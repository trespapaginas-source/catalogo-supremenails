import sys; sys.path.insert(0,".")
import json,sys
from PIL import Image,ImageDraw,ImageFont
from sw import swatch
C=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'colores_raw.json'))
by={}
for e in C.values(): by.setdefault(e['parent'],[]).append(e)
def sheet(parent,items,out,per=6,cw=190,ch=122):
    items=items[:per*5]; rows=(len(items)+per-1)//per
    S=Image.new('RGB',(per*cw,rows*ch),(255,255,255));d=ImageDraw.Draw(S)
    for i,e in enumerate(items):
        X=(i%per)*cw;Y=(i//per)*ch
        im=Image.open(e['file']).convert('RGB').resize((104,104));S.paste(im,(X+4,Y+4))
        sw=swatch(54,e['c'],e.get('c2'),e.get('c3'),e.get('fx')); S.paste(sw,(X+116,Y+14),sw)
        d.text((X+116,Y+74),e['sku'].replace(parent+'-',''),fill=(0,0,0)); d.text((X+116,Y+88),e['c']+(' '+e['fx'] if e.get('fx') else ''),fill=(110,110,110)); d.text((X+116,Y+102),(e.get('src','')[:12])+(' !' if e.get('review') else ''),fill=(190,60,60) if e.get('review') else (120,120,120))
    S.save(out,quality=88)
groups=sorted(by)
import itertools
for i in range(0,len(groups),4):
    g=groups[i:i+4]; imgs=[]
    for p in g:
        sheet(p,by[p],f'rv_{p}.jpg')
    print(i//4,g)
