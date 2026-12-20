"""Plan du propriétaire. À droite sur le papier = +Y, en bas = +X."""
from model import box,quad,tube,flush
from math import hypot,sin,cos,radians,tau
from pathlib import Path
Z=3.21
cream=(.97,.94,.88)
brass=(.68,.46,.24)
dark=(.12,.11,.10)
def textures():
    from PIL import Image,ImageOps,ImageEnhance
    ref=Path('References/Maison_Algerie')
    def photo(name):
        return Image.open(ref/name).convert('RGB')
    # Rectification des quatre angles du vantail, hors encadrement.
    d=photo('porte_couloir_C.jpeg')
    for k,size,pts in [('panneau',(400,900),(199,1092,135,2588,688,2842,780,886)),
                       ('imposte',(400,162),(199,713,193,1044,796,841,815,428))]:
        a=d.transform(size,Image.Transform.QUAD,pts,Image.Resampling.BICUBIC)
        ImageEnhance.Brightness(a).enhance(1.86).save('assets/'+k+'.png')
    for k,f,b in [('dalle','couloir.jpeg',(436,672,618,764)),('platre','couloir.jpeg',(672,124,719,221)),
                  ('chene','salon.png',(887,682,926,739)),('lin','salon.png',(698,350,732,377)),
                  ('tapis','salon.png',(447,846,612,941))]:
        a=photo(f).crop(b)
        w,h=a.size
        m=Image.new('RGB',(2*w,2*h))
        m.paste(a);m.paste(ImageOps.mirror(a),(w,0));m.paste(ImageOps.flip(m.crop((0,0,2*w,h))),(0,h))
        if k=='dalle':
            m.paste('#a39076',(0,0,3,2*h));m.paste('#a39076',(0,0,2*w,2))
        m.save('assets/'+k+'.png')

# axis 0 = mur parallèle à X, axis 1 = parallèle à Y.
segments=[]
doors={}
def wall(axis,fixed,start,end,*holes):
    for name,p,w in holes:
        segments.append((axis,fixed,start,p))
        doors[name]=(axis,fixed,p,w)
        start=p+w
    segments.append((axis,fixed,start,end))
wall(1,0,-.28,11)
wall(0,11,0,15,('Cour',12.91,1.27))
wall(0,1.56,0,3.35,('Balcon',1.22,1.24))
wall(1,3.35,-.28,1.56)
wall(0,-.24,3.35,7.45)
wall(1,7.45,-.28,7.78)
wall(0,1.56,7.45,11.16,('B',8.89,1.46))
wall(1,11.16,1.56,11,('A',2.92,1.13),('C',8.38,1.01))
wall(0,5.1,11.16,15)
wall(1,15,5.1,11)
wall(0,8.2,11.16,15,('Chambre 6',11.52,.98))
wall(0,7.78,7.45,11.16,('Salon',9.01,1.23))
wall(0,8.92,4,7.45,('Chambre 5',5.24,.94),('WC',6.48,.86))
wall(1,6.37,8.89,11)
wall(1,7.45,8.89,11)
wall(0,9.48,7.45,11.16,('Cuisine',9.87,.94))
wall(1,4,1.56,11,('Chambre 1',3.65,.91),('Chambre 2',5.32,.93),('Chambre 3',7.79,.96))
wall(0,4.78,0,4)
wall(0,7.85,0,4)
wall(0,3.48,4,5.45,('Chambre 4',4.24,.93))
wall(1,5.45,3.48,7.18)
wall(0,4.91,5.45,7.45)
wall(0,7.18,5.45,7.45,('Bain',5.87,.91))
wall(1,6.89,7.18,7.48)

# Buanderie : renfoncement avec machine sous le plan de travail

def rect(axis,f,a,b,t=.064):
    return (f-t,a,f+t,b) if axis else (a,f-t,b,f+t)
blocks=[rect(*s) for s in segments]+[(0,-.38,3.36,-.22),(7.4,-.38,15,-.22),(14.9,-.3,15.1,5.11)]
def furnishing(k,x,y,z,w,d,h,c=1,solid=False):
    box(k,x,y,Z+z,w,d,h,c)
    if solid:blocks.append((x,y,x+w,y+d))
def build(root):
    if not Path('assets/imposte.png').exists():textures()
    # main floor, ceiling, skirting and painted partitions
    for x,y,w,d in [(0,1.55,11.17,9.46),(3.36,-.24,4.08,1.79),(11.16,5.1,3.87,5.9)]:
        box('dalle',x,y,Z-.009,w,d,.009,1,.54)
        box('plain',x,y,5.91,w,d,.03,cream)
    for s in segments:
        x,y,X,Y=rect(*s)
        box('platre',x,y,Z,X-x,Y-y,2.7,1,1.55)
        box('plain',x-.013,y-.013,Z,X-x+.026,Y-y+.026,.098,cream)
        box('plain',x-.018,y-.018,5.83,X-x+.036,Y-y+.036,.076,cream)
    for name,(axis,f,p,w) in doors.items():
        def strip(a,b,z,h,k='plain',c=cream,t=.083):
            x,y,X,Y=rect(axis,f,a,b,t)
            box(k,x,y,Z+z,X-x,Y-y,h,c)
        strip(p,p+w,2.54,.16,'platre')
        for q in [p,p+w]:strip(q-.04,q+.04,0,2.56)
        strip(p,p+w,2.1,.06)
        strip(p,p+w,2.16,.38,'imposte',1,.027)
        strip(p,p+w,2.53,.042)
    decor()
    from PIL import Image,ImageDraw,ImageFilter
    shade=Image.new('L',(1024,768),255)
    pen=ImageDraw.Draw(shade)
    for x,y,X,Y in blocks:
        pen.rectangle((x*64,(12-Y)*64,X*64,(12-y)*64),fill=105)
    shade=shade.filter(ImageFilter.GaussianBlur(6))
    shade.save('assets/contacts.png')
    from panda3d.core import TexturePool
    root.setShaderInput('contactMap',TexturePool.loadTexture('assets/contacts.png'))
    flush(root)

def leaf(node,name,w):
    if name in ('A','B','Balcon'):
        for x in [0,w/2-.022,w-.045]:box('plain',x,-.024,0,.045,.048,2.1,cream)
        for z in [0,.28,.7,1.13,1.57,2.04]:box('plain',0,-.024,z,w,.049,.055,cream)
        box('plain',0,-.023,0,w,.046,.29,cream)
    else:
        box('plain',0,-.025,0,w,.05,2.1,cream)
        for y in [-.027,.027]:
            quad('panneau',[(0,y,0),(w,y,0),(w,y,2.1),(0,y,2.1)])
        for x in [0,w-.044]:box('plain',x,-.03,0,.044,.06,2.1,cream)
    for s in [-1,1]:
        box('plain',w-.165,s*.037-.01,.94,.115,.02,.102,dark)
        tube('plain',(w-.103,s*.037,.991),(w-.103,s*.092,.991),.019,.48)
        tube('plain',(w-.103,s*.092,.991),(w-.25,s*.092,.991),.018,.62)
    flush(node)

reverse={'Cuisine','C'}
class Doors:
    def __init__(self,parent):
        self.nodes={}
        self.double={}
        for name,(axis,f,p,w) in doors.items():
            if name in reverse:p+=w
            n=parent.attachNewNode(name)
            n.setPos(f if axis else p,p if axis else f,Z)
            if name in ('B','Balcon','Salon'):
                n2=parent.attachNewNode(name+' droit')
                n2.setPos(p+w,f,Z)
                leaf(n2,name,w/2)
                self.double[name]=n2
                w/=2
            leaf(n,name,w)
            self.nodes[name]=n
        self.reset()
    def reset(self):
        self.angles=dict.fromkeys(doors,0.)
        self.targets=self.angles.copy()
        for n in self.double.values():n.setH(180)
        for k,n in self.nodes.items():n.setH(90*doors[k][0]+180*(k in reverse))
    def distance(self,k,x,y,a):
        axis,f,p,w=doors[k]
        if k in reverse:p+=w
        dx=x-(f if axis else p);dy=y-(p if axis else f)
        if k in self.double:
            dx=min(dx,w-dx)
            w/=2
        t=radians(axis*90+a+180*(k in reverse))
        m=min(w,max(0,dx*cos(t)+dy*sin(t)))
        return hypot(dx-m*cos(t),dy-m*sin(t))
    def collision(self,x,y):
        return any(self.distance(k,x,y,a)<.272 for k,a in self.angles.items())
    def nearby(self,x,y,h):
        choices=[]
        for k,(axis,f,p,w) in doors.items():
            dx,dy=(f-x,p+w/2-y) if axis else (p+w/2-x,f-y)
            dist=hypot(dx,dy)
            if dist>1.82:continue
            dot=(dy*cos(radians(h))-dx*sin(radians(h)))/max(.001,dist)
            if dot<.35 and dist>.48:continue
            if any(blocked(x+dx*i/10,y+dy*i/10,.01) for i in range(1,10)):continue
            vx,vy=-sin(radians(h)),cos(radians(h))
            normal=vx if axis else vy
            step=((f-x) if axis else (f-y))/normal if abs(normal)>.001 else -1
            intercept=y+vy*step if axis else x+vx*step
            aimed=step>=0 and p<=intercept<=p+w
            choices.append((not aimed,dist-1.6*dot,k))
        return min(choices)[-1] if choices else None
    def toggle(self,k,x,y):
        axis,f,p,w=doors[k]
        side=(x-f if axis else f-y)
        swing={'B':-90,'Salon':-90,'Chambre 5':-90,'Chambre 6':-90,'Bain':-90,'Chambre 4':-90,'C':90,'Cuisine':-90,'WC':90,'Cour':90}
        self.targets[k]=0 if self.targets[k] else swing.get(k,90 if side>=0 else -90)
    def tick(self,x,y,dt):
        for k,a in self.angles.items():
            if a==self.targets[k]:continue
            b=a+max(-130*dt,min(130*dt,self.targets[k]-a))
            if self.distance(k,x,y,b)<.272:continue
            if k in self.double:self.double[k].setH(180-b)
            self.angles[k]=b
            self.nodes[k].setH(doors[k][0]*90+b+180*(k in reverse))

def blocked(x,y,r=.225):
    return any(a-r<x<c+r and b-r<y<d+r for a,b,c,d in blocks)

def decor():
    F=furnishing
    def legs(x,y,w,d,h):
        for i in [x+.035,x+w-.085]:
            for j in [y+.035,y+d-.085]:F('chene',i,j,0,.05,.05,h)
    def table(x,y,w,d,h):
        legs(x,y,w,d,h)
        F('chene',x,y,h,w,d,.065,1,True)
    def sofa(x,y,s):
        legs(x,y,.79,1.96,.17)
        F('lin',x,y,.17,.79,1.96,.24,1,True)
        F('lin',x+(.62 if s else 0),y,.41,.17,1.96,.52)
        for j in range(2):
            F('lin',x+.04,y+.1+.88*j,.403,.71,.86,.12)
            F('lin',x+(.51 if s else .12),y+.14+.86*j,.51,.16,.74,.34,.92)
        for j in [0,1.84]:F('lin',x,y+j,.38,.79,.12,.31)
    sofa(7.59,4.22,0);sofa(10.27,4.54,1)
    F('tapis',8.37,4.39,.003,1.91,2.52,.012)
    table(8.99,5.08,.64,1.14,.42)
    tube('chene',(9.31,5.64,3.7),(9.31,5.64,3.79),.094,.84,.16,40)
    table(8.26,2.69,.84,1.12,.728)
    for x,y in [(7.88,3),(9.07,3),(8.44,2.32),(8.44,3.71)]:
        legs(x,y,.4,.4,.42);F('chene',x,y,.42,.4,.4,.043,1,True)
        F('chene',x,y+(.37 if y>3 else 0),.46,.39,.036,.42)
    F('chene',7.54,6.36,0,.45,1.22,.55,1,True)
    F('plain',7.72,6.4,.61,.087,1.17,.72,(.044,.05,.06))
    for j in range(64):
        def arc(i):return (7.555,5.2+.49*cos(i*tau/64),4.93+.49*sin(i*tau/64))
        tube('plain',arc(j),arc(j+1),.027)
        quad('plain',[arc(j),arc(j+1),(7.555,5.2,4.93),(7.555,5.2,4.93)],1,1,(.68,.7,.67))
    for y in [2.83,4.09]:
        for i in range(6):F('lin',11.018+.025*cos(i*3),y+i*.034,.04,.055,.04,2.6,.88+.1*cos(i*3))
    for x in [8.64,10.42]:
        for i in range(6):F('lin',x+i*.034,1.7+.022*cos(i*3),.04,.04,.05,2.6,.88+.1*cos(i*3))
    tube('chene',(7.85,2,3.21),(7.85,2,3.61),.155,1,.21)
    for i in range(13):
        tube('bark',(7.85,2,3.61),(7.85+.22*cos(i*2),2+.22*sin(i*2),4+i*.06),.012)
        x,y,z=7.85+.22*cos(i*2),2+.22*sin(i*2),4+i*.06
        quad('leaves',[(x-.24,y,z-.16),(x+.24,y,z-.2),(x+.24,y,z+.23),(x-.24,y,z+.25)])
    # Poêle métallique et conduit dans le couloir
    F('chene',8.28,7.86,.09,.38,.54,.22,1,True)
    F('plain',8.28,7.86,.31,.38,.54,.59,(.43,.41,.36))
    for j in range(14):F('plain',8.33,7.92+j*.032,.91,.26,.01,.012,dark)
    tube('plain',(8.44,8.12,4.1),(8.44,8.12,5.92),.078,.59,None,32)
    # Chambres, deux rangées de part et d'autre du dégagement
    for i,(x,y) in enumerate([(.27,2.97),(.27,5.86),(.27,9.23),(5.15,.13),(4.25,9.76),(12.47,5.36)]):
        F('chene',x,y,.08,1.98,1.16,.22,1,True)
        F('lin',x,y,.3,1.98,1.16,.19)
        F('lin',x+.54,y-.02,.49,1.46,1.2,.08,[(.54,.72,.72),(.87,.68,.53),(.76,.79,.9)][i%3])
        F('lin',x+.1,y+.22,.49,.39,.73,.11)
        F('chene',x-.065,y,0,.074,1.16,.84)
    for x,y in [(.085,3.12),(.085,6.13),(.085,9.12),(14.89,6.08)]:
        F('plain',x,y,.82,.024,1.2,1.36,cream)
        for j in [0,.56]:F('plain',x+(-.02 if x>14 else .025),y+.04+j,.88,.015,.52,1.23,(.095,.155,.216))
    # Cuisine, salle d'eau, niche et WC
    for i in range(4):
        x=7.58+i*.57
        F('plain',x,10.33,0,.56,.58,.86,cream,True)
        F('plain',x,10.32,1.48,.56,.54,.82,cream)
        F('chene',x+.15,10.29,.71,.26,.033,.031)
    F('chene',7.55,10.27,.86,2.33,.65,.06)
    F('plain',8.22,10.35,.93,.58,.39,.014,(.34,.4,.42))
    tube('plain',(8.54,10.8,4.14),(8.54,10.8,4.45),.026,.61)
    tube('plain',(8.54,10.8,4.45),(8.54,10.6,4.45),.026,.61)
    F('plain',6.55,5.01,0,.76,1.89,.51,cream,True)
    F('plain',6.61,5.09,.51,.64,1.68,.02,(.55,.69,.75))
    F('plain',5.56,5.05,0,.69,.47,.84,cream,True)
    F('plain',6.58,10.4,0,.63,.41,.87,cream,True)
    F('plain',6.63,10,.05,.53,.49,.39,cream,True)
    F('plain',6.97,7.26,0,.41,.29,.87,cream,True)
    tube('plain',(7.18,7.56,3.66),(7.18,7.57,3.66),.16,.22,None,24)
    # Petit hall, volée vers l'étage sur la droite en entrant
    for i in range(9):F('dalle',11.36+i*.164,9.93,0,.163,.93,.168*(i+1),1,True)
    tube('chene',(11.37,9.92,4.18),(12.84,9.92,5.55),.038)
    for i in range(9):
        x=11.39+i*.164
        tube('plain',(x,9.92,3.34+i*.168),(x,9.92,4.18+i*.155),.017,.38)
    for x,y in [(9.3,5.5),(9.1,8.69),(4.75,6.14),(13.55,9.29),(8.64,10.13),(2,3),(2,6),(2,9),(6,2),(5,9),(13.2,6.7),(6.45,6)]:
        tube('plain',(x,y,5.88),(x,y,5.91),.148,.63)
        tube('bulb',(x,y,5.8),(x,y,5.89),.125,1,.13,24)




