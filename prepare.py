from PIL import Image,ImageOps,ImageDraw,ImageFilter
import numpy as np,glob,wave
from pathlib import Path
out=Path('assets')
out.mkdir(exist_ok=True)
night,angle,front,valley,lane=[Image.open(f).convert('RGB') for f in sorted(glob.glob('References/Maison_Algerie/0[1-5]_*.jpeg'))]
def save(im,k): im.save(out/(k+'.png'))
def tile(k,im,rect):
    a=im.crop(rect)
    w,h=a.size
    b=Image.new('RGB',(2*w,2*h))
    for j in range(2):
        for i in range(2):
            p=ImageOps.mirror(a) if i else a
            b.paste(ImageOps.flip(p) if j else p,(w*i,h*j))
    save(b,k)
tile('lime',front,(83,467,135,547))
tile('rough',front,(317,728,388,787))
tile('cement',front,(270,917,340,1045))
tile('path',lane,(630,1070,995,1380))
tile('earth',valley,(405,1200,675,1460))
tile('ivy',night,(297,439,495,526))
tile('stone',lane,(844,826,884,846))
tile('metal',front,(658,925,694,994))
tile('cloud',valley,(320,8,803,530))
tile('bark',lane,(372,931,389,1000))
for k,im,rect in [
 ('gate',angle,(976,928,1111,1166)),('glass',front,(829,444,1046,537)),
 ('unit',front,(777,533,832,566)),('wood',front,(660,469,739,553)),
 ('door',front,(694,692,776,751)),('slat',front,(113,910,251,1038)),
 ('blind',front,(155,493,222,562)),('vent',front,(380,875,532,891)),
 ('box',front,(842,960,861,993)),('ridge',valley,(0,0,1152,1536)),
 ('hedge',night,(586,137,1112,530))]:
    save(im.crop(rect),k)
# Individual leafy sprays from the citrus, with the bright sky removed
a=np.array(lane.crop((171,555,471,801))).astype(float)
r,g,b=a.transpose(2,0,1)
y,x=np.mgrid[-1:1:246j,-1:1:300j]
# Break the edge into leaf-sized irregular clusters
edge=np.random.default_rng(42).random((19,21))*255
mask=np.array(Image.fromarray(edge.astype('uint8')).resize((300,246),Image.Resampling.BICUBIC))/255
alpha=(g>b*1.13)&(g>r*1.02)&(x*x+y*y<.15+.81*mask)&(g>38)
save(Image.fromarray(np.dstack((a,alpha*255)).astype('uint8')),'leaves')
# Curved cut-outs in a single repeating concrete panel
a=front.crop((683,759,713,782)).resize((128,100))
m=Image.new('L',a.size,255)
d=ImageDraw.Draw(m)
for i in [-1,1]:
    for j in [-1,1]:
        pts=[(64+i*t,50+j*(t*.74+s*11*np.sin(t*np.pi/54))) for s in [1,-1] for t in (range(4,54) if s==1 else range(53,3,-1))]
        d.polygon(pts,0)
a.putalpha(m);save(a,'rail')
for k in ['plain','star','bulb']:save(Image.new('RGB',(8,8),'white'),k)
# Local sound design, deterministic independent loops
rng=np.random.default_rng(951)
sr=24000
def sound(name,a):
    with wave.open(str(out/(name+'.wav')),'wb') as f:
        f.setparams((1,2,sr,0,'NONE','NONE'))
        f.writeframes((np.clip(a,-1,1)*32760).astype('<i2').tobytes())
def noise(t,n):
    return np.interp(t,np.linspace(0,t[-1],n),rng.standard_normal(n))
t=np.arange(sr*24)/sr
sound('wind',(.19*noise(t,2400)+.07*noise(t,20000)+.017*noise(t,len(t)))*(.51+.28*np.sin(t*np.pi/6)+.13*np.cos(t*np.pi/2))*np.minimum(1,np.sin(np.pi*t/24)*9))
for k in range(3):
    a=np.zeros_like(t)
    for i in np.arange(.3,22,1.79+.31*k):
        if rng.random()<.25:continue
        for j in range(4+k):
            u=t-i-.084*j
            ok=(u>0)&(u<.059)
            v=u[ok]
            a[ok]=.24*np.sin(6.28318*v*(3270+371*k+1780*v))*np.sin(np.pi*v/.059)**2
    sound('insect'+str(k),a)
    u=t[:6000]
    sound('foot'+str(k),(.58*noise(u,86)+.21*noise(u,1200))*np.exp(-24*u)*np.minimum(1,270*u))
u=t[:13000]
sound('latch',.28*noise(u,530)*(np.exp(-40*u)+np.exp(-42*abs(u-.18)))+.059*np.sin(6.283*u*(237-64*u))*np.sin(np.pi*u/u[-1])**3)


