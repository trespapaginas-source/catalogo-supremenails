import sys; sys.path.insert(0,'.')
import json,colorsys,statistics,re
from PIL import Image
import names as N
from pipe import SPEC,EXCLUDE,spec_for,crop_pixels,hsv,hexc,T
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def dominant2(px,k=1,thin=False,bright=False):
    fg=[p for p in px if not (hsv(p)[2]>0.94 and hsv(p)[1]<0.10)]
    if len(fg)<8: fg=px
    smin=0.18 if thin else 0.22; vmin=0.25 if (thin or bright) else 0.16
    sat=[p for p in fg if hsv(p)[1]>smin and vmin<hsv(p)[2]<0.99]
    frac=0.03 if thin else 0.12
    res=[]
    if len(sat)>=max(5,frac*len(fg)):
        bins={}
        for p in sat: bins.setdefault(int(hsv(p)[0]*18)%18,[]).append(p)
        sc=sorted(bins.items(),key=lambda kv:-sum(0.5+hsv(q)[1] for q in kv[1])); used=set()
        for b,ps in sc:
            if b in used: continue
            grp=list(ps)
            for nb in ((b-1)%18,(b+1)%18):
                if nb in bins and nb not in used: grp+=bins[nb]; used.add(nb)
            used.add(b)
            col=tuple(int(statistics.median(q[i] for q in grp)) for i in range(3))
            if res:
                if len(grp)<0.4*res[0][1]: continue
                h0=hsv(res[0][0])[0]; h1=hsv(col)[0]; dh=min(abs(h0-h1),1-abs(h0-h1))*360
                if dh<35: continue
            res.append((col,len(grp)))
            if len(res)>=k: break
    else:
        nn=[p for p in fg if hsv(p)[2]>0.2] if thin else fg
        if len(nn)<5: nn=fg
        col=tuple(int(statistics.median(q[i] for q in nn)) for i in range(3)); res.append((col,len(nn)))
    return res
def texture(im,reg):
    w,h=im.size; x0,y0,x1,y1=reg
    c=im.crop((int(w*x0),int(h*y0),int(w*x1),int(h*y1))).convert('L'); W,H=c.size; px=c.load(); s=0;n=0
    for y in range(0,H-1):
        for x in range(0,W-1):
            s+=abs(px[x,y]-px[x+1,y])+abs(px[x,y]-px[x,y+1]); n+=2
    return s/max(n,1)
def famclass(c):
    h,s,v=hsv(c)
    if v<0.2: return 'negro'
    if s<0.12: return 'neutro'
    return 'color'
def hue_dist(a,b): return min(abs(hsv(a)[0]-hsv(b)[0]),1-abs(hsv(a)[0]-hsv(b)[0]))*360
def mix(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def name_color(o):
    sku=o['sku']
    if o['parent'].upper()=='ACRI028' and '-COL' in sku:
        k=sku.split('-COL')[1]; 
        if k in N.COL: return rgb(N.COL[k][1]), N.COL[k]
        return None,None
    if o['parent'].upper()=='GELMY018': return None,None     # «NEGRO» es parte del nombre del producto, no del color de cada variante
    up=o['nombre'].upper()
    for w,hx in N.PALABRAS:
        if re.search(r'\b'+w+r'\b',up): return rgb(hx),None
    return None,None
THIN={'SEMI016','SEMI021','SEMI024','SEMI030','SEMI031','SEMI032','SEMI038','SEMI044','SEMI015'}
BRIGHT={'GLITT003','GLITT004','GLITT020','GLITT022','GLITT001','GELMY018','GELMY010','GELMY012'}
# correcciones puntuales (visible en la hoja de revisión): sku -> hex
MANUAL={'SEMI016-BOTA':('#D81B22','rojo vivo del pincel'),'SEMI016-PINO':('#237A43','verde del pincel'),
 'SEMI016-BAMB':('#D2A54B','dorado con rojo y verde (brillo multicolor)'),'SEMI016-SANTAC':('#B3151C','rojo con brillo'),
 'SEMI016-COPODN':('#B4CBD8','azul hielo con plata'),'SEMI016-CAMP':('#B7B9BB','plata con brillo'),'SEMI016-NOCHEB':('#1B3FC4','azul con brillo'),
 'SEMI021-07':('#161616','esmalte negro (frasco negro)'),'SEMI021-012':('#C9C7E0','esmalte lila (frasco lila)'),'ACRI028-COL079':('#9A6FC4','kaleidoscopio: lila con amarillo y rosa (etiqueta)'),'GELMY015-01':('#F4F4F2','tapa blanca con aro negro'),'GEL001-01':('#D4AF37','dorado (nombre del producto)'),'GEL001-02':('#C0C0C0','plateado (nombre del producto)')}
if __name__=='__main__':
    out={}
    for o in T:
        P=o['parent'].upper()
        if P in EXCLUDE: continue
        sp=spec_for(o['sku'],P)
        if not sp:
            Nc,_i=name_color(o)
            if Nc is not None and P in ('GELMY011','GEL003'):
                out[o['sku']]=dict(sku=o['sku'],parent=P,nombre=o['nombre'],file=o['file'],fx=None,review=False,src='nombre',c=hexc(Nc),nota='color tomado del nombre del producto')
            continue
        im=Image.open(o['file']).convert('RGB')
        multi=sp.get('multi'); regs=sp['reg']
        d=dominant2(crop_pixels(im,regs),3 if multi else 1,thin=(P in THIN),bright=(P in BRIGHT))
        V=d[0][0]; e=dict(sku=o['sku'],parent=P,nombre=o['nombre'],file=o['file'],fx=sp.get('fx'),review=False,src='foto')
        e['visual']=hexc(V); c2=c3=None
        if sp.get('fx')=='duo':
            c2=dominant2(crop_pixels(im,sp['reg2']),1)[0][0]
        elif len(d)>1: c2=d[1][0]
        if len(d)>2: c3=d[2][0]
        c=V
        # --- reconciliar con el nombre / etiqueta ---
        Nc,info=name_color(o)
        if Nc is not None:
            cv,cn=famclass(V),famclass(Nc)
            if cn=='color' and cv in ('neutro','negro'):
                c=mix(Nc,V,0.25) if cv=='neutro' else Nc; e['src']='nombre'; e['nota']='la foto no muestra el color; se usa el de la etiqueta'
            elif cn in ('neutro','negro') and cv=='color':
                c=Nc; e['src']='nombre'; e['review']=True; e['nota']='la foto muestra un color distinto al del nombre; se usa el del nombre'
            elif cn=='color' and cv=='color':
                if hue_dist(V,Nc)<=35:
                    c=V; e['src']='foto+nombre'
                    if hsv(Nc)[2]-hsv(V)[2]>0.25 and o['parent'].upper()=='ACRI028':
                        c=mix(V,Nc,0.75); e['src']='foto+nombre'; e['nota']='la foto sale más oscura que el producto; tono aclarado con el de la etiqueta'
                elif hsv(V)[2]<0.30 and hsv(Nc)[2]>0.6:
                    c=Nc; e['src']='nombre'; e['review']=True; e['nota']='la foto sale casi negra; se usa el color de la etiqueta'
                else: c=V; e['src']='foto'; e['review']=True; e['nota']='el color de la foto no coincide con el nombre; revisar'
            else: c=Nc if cn!=cv else V; e['src']='nombre' if cn!=cv else 'foto+nombre'
        if o['sku'] in MANUAL: c=rgb(MANUAL[o['sku']][0]); e['src']='manual'; e['nota']=MANUAL[o['sku']][1]
        if P in THIN and e['src']!='manual':
            h,sa,v=colorsys.rgb_to_hsv(*[x/255 for x in c])
            if sa>0.12: sa=min(1,sa*1.15)
            v=max(v,0.42) if sa>0.12 else max(v,0.55)
            c=tuple(int(x*255) for x in colorsys.hsv_to_rgb(h,sa,v)); e['nota']='tono aclarado: la punta del pincel se ve oscura en la foto'
        e['c']=hexc(c)
        if c2 is not None and not (sp.get('fx') in ('glitter','gato') and hue_dist(c,c2)<35 and famclass(c2)=='color'): e['c2']=hexc(c2)
        if c3 is not None: e['c3']=hexc(c3)
        # --- acabado (efecto) ---
        if o['parent'].upper()=='ACRI028' and '-COL' in o['sku']:
            k=o['sku'].split('-COL')[1]
            if k in N.COL:
                e['linea']=N.COL[k][2]; e['etiqueta']=N.COL[k][0]
                e['fx']='glitter' if N.COL[k][2] in N.BRILLO else None
                if e['fx']=='glitter' and 'c2' in e: del e['c2']
                e.pop('c3',None); e.pop('c2',None)
        if P=='ACRI019':
            t=texture(im,sp['reg'][0]); e['textura']=round(t,1); e['fx']='glitter' if t>5.5 else None
            e.pop('c2',None); e.pop('c3',None)
        if P=='GEL001': e['fx']='metal'
        if P=='GELMY013' or P=='GEL003': pass
        EX={'SEMI016-BAMB':{'c2':'#C8402F','c3':'#4C9A5A'},'SEMI016-COPODN':{'c2':'#EEF2F5'}}
        if o['sku'] in EX: e.update(EX[o['sku']]); e['review']=True
        if o['sku']=='ACRI028-COL079': e['fx']='aurora'; e['c2']='#D7DC4B'; e['c3']='#C95FA8'; e['review']=True
        if o['sku'] in N.ROTULOS: e['rotulo']=N.ROTULOS[o['sku']]
        if o['sku'] in ('SEMI016-BOTA','SEMI016-PINO'): e['fx']=None; e.pop('c2',None); e.pop('c3',None)      # esmalte liso, sin brillo
        if o['sku']=='SEMI021-01': continue                      # foto de promoción con varios frascos: sin color
        out[o['sku']]=e
    json.dump(out,open('colores_v2.json','w'))
    print(len(out),'variantes;',sum(1 for e in out.values() if e['review']),'marcadas para revisar')
