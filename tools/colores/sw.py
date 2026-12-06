import math,random,colorsys
from PIL import Image,ImageDraw,ImageFilter
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def swatch(size,c,c2=None,c3=None,fx=None,K=4):
    S=size*K; im=Image.new('RGBA',(S,S),(0,0,0,0)); px=im.load()
    c=rgb(c); c2=rgb(c2) if c2 else None; c3=rgb(c3) if c3 else None
    cx=cy=S/2; R=S/2-1
    for y in range(S):
        for x in range(S):
            dx,dy=x-cx,y-cy; r=math.hypot(dx,dy)
            if r>R: continue
            col=c
            if fx=='duo' and c2: col=c if dx<0 else c2
            elif fx=='aurora' and c2:
                a=(math.atan2(dy,dx)/(2*math.pi))%1; cs=[c,c2,c3 or c,c]
                t=a*3; i=int(t)%3; col=lerp(cs[i],cs[i+1],t-int(t))
            elif fx=='metal':
                t=(dx+dy)/(2*R)*0.5+0.5; col=lerp(tuple(min(255,int(v*1.25+18)) for v in c),tuple(int(v*0.78) for v in c),t)
            elif fx=='gato':
                base=c; t=(dx*0.7-dy*0.7)/R
                col=lerp(base,(c2 or base),max(0,1-abs(t+0.1)*2.2)*0.9)
            elif fx=='glitter' and c2:
                col=lerp(c,c2,0.5+0.5*math.sin((dx*0.9+dy)/R*3))
            elif fx=='perla':
                col=lerp(c,(255,255,255),max(0,1-math.hypot(dx+R*0.35,dy+R*0.35)/(R*0.9))*0.55)
            px[x,y]=col+(255,)
    d=ImageDraw.Draw(im)
    # brillo suave
    hl=Image.new('RGBA',(S,S),(0,0,0,0)); hd=ImageDraw.Draw(hl)
    hd.ellipse((S*0.18,S*0.12,S*0.62,S*0.46),fill=(255,255,255,70)); hl=hl.filter(ImageFilter.GaussianBlur(S*0.05)); im=Image.alpha_composite(im,hl)
    if fx in ('glitter',):
        random.seed(7); d=ImageDraw.Draw(im)
        for _ in range(7):
            a=random.random()*6.28; rr=random.random()*R*0.78; x=cx+math.cos(a)*rr; y=cy+math.sin(a)*rr; s=S*0.04
            d.polygon([(x,y-s*1.6),(x+s*0.5,y-s*0.5),(x+s*1.6,y),(x+s*0.5,y+s*0.5),(x,y+s*1.6),(x-s*0.5,y+s*0.5),(x-s*1.6,y),(x-s*0.5,y-s*0.5)],fill=(255,255,255,230))
    d=ImageDraw.Draw(im); d.ellipse((1,1,S-2,S-2),outline=(0,0,0,40),width=K)
    return im.resize((size,size),Image.LANCZOS)
