"""Explanatory diagram. Run with Pillow from the repository root."""
import math as m
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
@lru_cache(None)
def font(z,b):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',z*2)
navy='#0b2035';white='#edf6f8';mint='#5ae4d1';muted='#a0bfd2';gold='#ffb750'
frames=[]
# Release from sin(theta)=0.6 at rest. Integrate the shared ODE with Verlet.
a=m.asin(.6);w=0
period=2*m.pi/m.sqrt(9.8)*sum((m.comb(2*i,i)/4**i)**2*.1**i for i in range(14))
dt=period/6000
for j in range(60):
    im=Image.new('RGB',(2160,872),navy);d=ImageDraw.Draw(im)
    def text(x,y,s,z=18,c=white,b=False,anchor='mm'):
        d.text((x*2,y*2),s,font=font(z,b),fill=c,anchor=anchor)
    def line(x,y,X,Y,c,v=1):d.line((2*x,2*y,2*X,2*Y),fill=c,width=2*v)
    def dot(x,y,r,c):d.ellipse(((x-r)*2,(y-r)*2,(x+r)*2,(y+r)*2),fill=c)
    text(38,40,'TRIA  5D',29,white,True,'lm')
    text(1038,40,'OBSERVE    /    01     +     02     +     03',16,mint,True,'rm')
    line(38,75,1042,75,'#345064')
    for idx,L in enumerate([.5,1,2]):
        x=192+348*idx;y=111;r=92*L
        for dy in range(0,189,8):line(x,y+dy,x,y+dy+3,'#476477')
        for k in range(-16,17):
            t=m.asin(.6)*k/16;dot(x+r*m.sin(t),y+r*m.cos(t),1.5,'#5f8299')
        X=x+r*m.sin(a);Y=y+r*m.cos(a)
        line(x,y,X,Y,mint,3);dot(X,Y,10,gold);dot(x,y,5,white)
        line(x-18,y-5,x+18,y-5,white,3)
        text(x,344,'ABC'[idx]+'    /    '+str(float(L))+' m',22,white,True)
        if idx<2:line(x+174,100,x+174,355,'#233f57')
    text(540,397,'Same angle. Different lengths. What would you measure next?',23,mint,True)
    frames.append(im.resize((1080,436),Image.Resampling.LANCZOS))
    for step in range(100):
        w-=4.9*m.sin(a)*dt;a+=w*dt;w-=4.9*m.sin(a)*dt
assert abs(a-m.asin(.6))<1e-5
palette=frames[0].quantize(80)
frames=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
frames[0].save('assets/pendulums.gif',save_all=True,append_images=frames[1:],duration=60,loop=0,optimize=True)
