import json,colorsys,statistics,re,sys
from PIL import Image,ImageDraw,ImageFont
T=json.load(open('target.json'))
# ---------- especificación por producto: regiones normalizadas (x0,y0,x1,y1) ----------
SPEC={
 'ACRI019':dict(reg=[(.30,.42,.70,.75)]),
 'ACRI028-COL':dict(reg=[(.28,.60,.72,.76)]),
 'ACRI028-AC':dict(reg=[(.30,.60,.70,.80)]),
 'GEL001':dict(reg=[(.30,.30,.70,.60)],fx='metal'),
 'GELMY004':dict(reg=[(.22,.40,.31,.55),(.69,.40,.78,.55)]),
 'GELMY005':dict(reg=[(.33,.525,.67,.555)]),
 'GELMY006':dict(reg=[(.36,.18,.64,.25),(.36,.62,.64,.68)]),
 'GELMY008':dict(reg=[(.08,.12,.30,.75)],fx='glitter'),
 'GELMY009':dict(reg=[(.06,.25,.45,.45)],fx='aurora',multi=True),
 'GELMY010':dict(reg=[(.28,.52,.72,.62)],fx='glitter'),
 'GELMY012':dict(reg=[(.43,.58,.57,.72)],fx='glitter'),
 'GELMY013':dict(reg=[(.32,.52,.46,.72)],reg2=[(.54,.52,.68,.72)],fx='duo'),
 'GELMY015':dict(reg=[(.32,.25,.68,.40)]),
 'GELMY018':dict(reg=[(.35,.255,.65,.31)],fx='glitter'),
 'GLITT001':dict(reg=[(.40,.30,.80,.70)],fx='perla'),
 'GLITT003':dict(reg=[(.15,.25,.85,.85)],fx='glitter',multi=True),
 'GLITT004':dict(reg=[(.20,.35,.80,.80)],fx='glitter',multi=True),
 'GLITT020':dict(reg=[(.25,.20,.75,.70)],fx='glitter',multi=True),
 'GLITT022':dict(reg=[(.15,.45,.85,.85)],fx='glitter',multi=True),
 'SEMI005':dict(reg=[(.32,.15,.68,.92)]),
 'SEMI006':dict(reg=[(.38,.12,.62,.85)],fx='gato',multi=True),
 'SEMI007':dict(reg=[(.16,.50,.34,.92)]),
 'SEMI008':dict(reg=[(.38,.60,.62,.72)]),
 'SEMI015':dict(reg=[(.64,.04,.78,.26)]),
 'SEMI016':dict(reg=[(.66,.03,.76,.30),(.14,.10,.36,.20)],fx='glitter',multi=True),
 'SEMI021':dict(reg=[(.22,.55,.52,.88)]),
 'SEMI018':dict(reg=[(.41,.445,.59,.53),(.41,.70,.59,.82)]),
 'SEMI019':dict(reg=[(.28,.58,.72,.85)]),
 'SEMI023':dict(reg=[(.38,.12,.62,.85)],fx='gato',multi=True),
 'SEMI024':dict(reg=[(.60,.04,.74,.26)],fx='glitter'),
 'SEMI030':dict(reg=[(.64,.04,.78,.25)]),
 'SEMI031':dict(reg=[(.62,.04,.74,.26)],fx='glitter'),
 'SEMI032':dict(reg=[(.64,.04,.76,.26)],fx='glitter'),
 'SEMI038':dict(reg=[(.62,.05,.74,.26)]),
 'SEMI044':dict(reg=[(.63,.04,.75,.30)]),
 'SEMIVS0002':dict(reg=[(.30,.12,.70,.95)]),
 'SEMIVS0003':dict(reg=[(.30,.12,.70,.95)]),
}
EXCLUDE=set()      # (SEMI016 y SEMI021 ya no se excluyen: cada variante es un esmalte de otro color)
def spec_for(sku,parent):
    p=parent.upper()
    if p=='ACRI028': return SPEC['ACRI028-COL'] if '-COL' in sku else (SPEC['ACRI028-AC'] if '-AC' in sku else None)
    return SPEC.get(p)
def crop_pixels(im,regs):
    w,h=im.size;out=[]
    for x0,y0,x1,y1 in regs:
        c=im.crop((int(w*x0),int(h*y0),max(int(w*x1),int(w*x0)+1),max(int(h*y1),int(h*y0)+1)))
        out+=list(c.getdata())
    return out
def hsv(p): return colorsys.rgb_to_hsv(p[0]/255,p[1]/255,p[2]/255)
def dominant(px,k=2):
    fg=[p for p in px if not (hsv(p)[2]>0.94 and hsv(p)[1]<0.10)]       # sin el fondo blanco
    if len(fg)<8: fg=px
    sat=[p for p in fg if hsv(p)[1]>0.22 and 0.16<hsv(p)[2]<0.99]
    res=[]
    if len(sat)>=max(6,0.12*len(fg)):
        bins={}
        for p in sat:
            h,s,v=hsv(p); bins.setdefault(int(h*18)%18,[]).append(p)
        # fusionar bins vecinos
        sc=sorted(bins.items(),key=lambda kv:-sum(0.5+hsv(q)[1] for q in kv[1]))
        used=set()
        for b,ps in sc:
            if b in used: continue
            grp=list(ps)
            for nb in ((b-1)%18,(b+1)%18):
                if nb in bins and nb not in used: grp+=bins[nb]; used.add(nb)
            used.add(b)
            col=tuple(int(statistics.median(q[i] for q in grp)) for i in range(3))
            res.append((col,len(grp)))
            if len(res)>=k: break
    else:
        col=tuple(int(statistics.median(q[i] for q in fg)) for i in range(3)); res.append((col,len(fg)))
    return res
def hexc(c): return '#%02X%02X%02X'%tuple(c)
if __name__=='__main__':
    out={}
    for o in T:
        P=o['parent'].upper()
        if P in EXCLUDE: continue
        sp=spec_for(o['sku'],P)
        if not sp: continue
        im=Image.open(o['file']).convert('RGB')
        d=dominant(crop_pixels(im,sp['reg']),3 if sp.get('multi') else 1)
        e=dict(sku=o['sku'],parent=P,nombre=o['nombre'],file=o['file'],c=hexc(d[0][0]),fx=sp.get('fx'))
        if sp.get('fx')=='duo':
            d2=dominant(crop_pixels(im,sp['reg2']),1); e['c2']=hexc(d2[0][0])
        elif len(d)>1: e['c2']=hexc(d[1][0])
        if len(d)>2: e['c3']=hexc(d[2][0])
        out[o['sku']]=e
    json.dump(out,open('colores_raw.json','w'))
    print(len(out),'variantes con color extraído')
