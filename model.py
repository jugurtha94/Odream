from panda3d.core import *
from math import *
from random import Random
from collections import defaultdict
R=Random(139)
u=R.uniform
batches=defaultdict(list)
def quad(k,pts,w=1,h=1,c=1):
    if isinstance(c,(float,int)):c=(c,c,c)
    batches[k].append((pts,w,h,c))
def box(k,x,y,z,w,d,h,c=1,s=0):
    X,Y,Z=x+w,y+d,z+h
    a,b,e=(w/s,d/s,h/s) if s else (1,1,1)
    for p,q,r,t,v,l in [(x,y,X,y,a,.94),(X,y,X,Y,b,.86),(X,Y,x,Y,a,.78),(x,Y,x,y,b,.71)]:
        quad(k,[(p,q,z),(r,t,z),(r,t,Z),(p,q,Z)],v,e,tuple(l*i for i in c) if isinstance(c,tuple) else l*c)
    quad(k,[(x,y,Z),(X,y,Z),(X,Y,Z),(x,Y,Z)],a,b,c)
    quad(k,[(x,Y,z),(X,Y,z),(X,y,z),(x,y,z)],a,b,.46)
def tube(k,start,end,r,c=1,top=None,n=9):
    a=Vec3(*start); b=Vec3(*end);v=(b-a).normalized()
    p=v.cross(Vec3(0,0,1) if abs(v.z)<.97 else Vec3(1,0,0)).normalized()
    q=p.cross(v)
    for j in range(n+1):
        t=j*2*pi/n
        m=p*cos(t)+q*sin(t)
        if j:quad(k,[a+last*r,a+m*r,b+m*(top if top!=None else r),b+last*(top if top!=None else r)],1,1,c*(.78+.21*m.z-.11*m.y))
        last=m
def shadows():
    from PIL import Image,ImageDraw,ImageFilter
    # Ground contact and oblique projection of branches, roofs and surroundings
    im=Image.new('L',(1536,1536),255)
    draw=ImageDraw.Draw(im)
    for k,data in batches.items():
        if k in ['ridge','cloud','star','earth','path','ivy','hedge']:continue
        for pts,*_ in data:
            poly=[]
            for x,y,z in pts:
                h=z-min(3.2,max(0,y*3.2/11))
                poly.append(((x+16+.45*max(0,h))*32,(32-y-.29*max(0,h))*32))
            if k=='leaves':
                X=sum(p[0] for p in poly)/4;Y=sum(p[1] for p in poly)/4
                r=max(p[0] for p in poly)-X
                draw.ellipse((X-r*.65,Y-r*.51,X+r*.65,Y+r*.51),fill=127)
            else:draw.polygon(poly,fill=93)
    im.filter(ImageFilter.GaussianBlur(4.5)).save('assets/shade.png')

def flush(root):
    for k,data in batches.items():
        fmt=GeomVertexFormat.get_v3c4t2()
        buf=GeomVertexData(k,fmt,Geom.UHStatic);buf.set_num_rows(len(data)*4)
        v,col,uv=[GeomVertexWriter(buf,n) for n in ('vertex','color','texcoord')]
        tris=GeomTriangles(Geom.UHStatic);tris.set_index_type(Geom.NTUint32)
        for i,(pts,w,h,c,*bounds) in enumerate(data):
            lo,hi=bounds or (0,w)
            for pt,st in zip(pts,[(lo,0),(hi,0),(hi,h),(lo,h)]):
                v.add_data3(*pt);uv.add_data2(*st);col.add_data4(*c,1)
            j=i*4;tris.add_vertices(j,j+1,j+2);tris.add_vertices(j,j+2,j+3)
        geo=Geom(buf);geo.add_primitive(tris)
        node=GeomNode(k);node.add_geom(geo)
        np=root.attach_new_node(node);np.set_two_sided(True)
        tex=TexturePool.load_texture('assets/'+k+'.png')
        tex.set_minfilter(SamplerState.FTLinearMipmapLinear);tex.set_anisotropic_degree(4)
        np.set_texture(tex)
    batches.clear()
def balcony(x,y,z,w,side=False):
    for k,b,h,t in [('rough',0,.6,.16),('rail',.6,.32,.045),('cement',.92,.066,.22)]:
        if k=='rail':
            a=(x,y,z+b);p=(x,y+w,z+b) if side else (x+w,y,z+b)
            quad(k,[a,p,(*p[:2],p[2]+h),(*a[:2],a[2]+h)],round(w/.395),1)
        elif side:box(k,x-t/2,y,z+b,t,w,h,1,1.8)
        else:box(k,x,y-t/2,z+b,w,t,h,1,1.8)
def frame(x,y,z,w,h,k,ped=True):
    box('cement',x-.065,y-.045,z-.055,w+.13,.06,h+.11,.41)
    box(k,x,y-.08,z,w,.049,h)
    box('rough',x-.1,y-.16,z-.077,w+.2,.22,.07)
    if ped:
        Z=z+h+.13
        box('cement',x-.13,y-.135,Z,w+.26,.16,.055)
        for X in (x-.12,x+w+.12):tube('cement',(X,y-.095,Z+.04),(x+w/2,y-.095,Z+.24),.042)
def dish(x,y,z):
    tube('metal',(x,y,z-.65),(x,y,z),.026)
    for i in range(40):
        def p(j,r):return (x+r*cos(j*pi/20),y-r*r*.5+r*.4*sin(j*pi/20),z+r*.92*sin(j*pi/20))
        quad('plain',[p(i,0),p(i,.36),p(i+1,.36),p(i+1,0)],1,1,.78+.12*sin(i*pi/20))
    tube('plain',(x,y,z-.3),(x-.19,y-.38,z+.17),.014,.2)
def house():
    box('cement',0,0,-.35,14,11,3.54,1,2.4)
    for x,w,k,h in [(.75,2.18,'slat',2.52),(4.33,2.28,'plain',2.5),(8.1,2.33,'metal',2.53),(11.6,2,'metal',1.97)]:
        box('plain',x-.04,-.055,0,w+.08,.06,h+.06,.07)
        box(k,x,-.085,0,w,.04,h,.033 if k=='plain' else 1)
        box('vent',x,-.04,2.7,w,.05,.18)
        if k=='metal':box('metal',x+w/2,-.12,0,.03,.04,h,.46)
    box('box',10.72,-.16,1.19,.32,.17,.48)
    box('metal',12.65,-.09,0,.96,1.1,1.93,.36)
    for z in [3.04,5.95,8.94]:
        box('cement',-.1,-.38,z,14.22,11.45 if z<5 else 6.19,.16,1,2)
        if z>5:box('cement',-.1,5.81,z,12.12,5.26,.16,1,2)
    box('rough',3.31,-.34,3.2,4.12,.025,2.75,1,1.85)
    frame(4.72,-.35,4.01,1.13,1.22,'blind')
    for x,w in [(0,3.33),(7.44,7.56)]: balcony(x,-.29,3.21,w)
    balcony(15,-.27,3.21,5.37,True)
    for x,y in [(0,0),(11.3,-.24),(13.8,-.25),(13.8,5.26)]:
        box('cement',x,y,3.2,.2,.2,2.76)
    for x,w in [(0,3.85),(7.46,6.54)]:
        box('lime',x,-.3,6.1,w,6.1,2.9,1,2.6)
        box('lime',x,5.8,6.1,min(w,12-x),5.21,2.9,1,2.6)
    box('lime',3.85,1.44,6.1,3.61,9.56,2.9,.87,2)
    box('lime',3.85,-.3,8.61,3.61,1.75,.39,1,2)
    balcony(3.85,-.27,6.1,3.61)
    frame(5,1.42,6.1,1.32,1.97,'metal')
    frame(1.37,-.31,6.97,1,1.06,'blind')
    frame(8.43,-.31,6.96,1.04,1.14,'wood')
    frame(10.73,-.31,7.16,2.98,1.18,'glass',False)
    box('rail',10.84,-.36,6.77,2.77,.028,.33,1,.36)
    for z in [8.68,9.08]:box('cement',0,-.36,z,14,.18,.068,1,3)
    for x,z in [(10.1,6.85),(7.92,5.04)]:box('unit',x,-.77,z,.71,.53,.45)
    for pos in [(.71,-.11,4.51),(8.21,-.19,4.49),(4.55,-.11,7.53)]:dish(*pos)
    for x,y,h in [(7.52,-.53,9.1),(14.09,.24,9)]:
        tube('cement',(x,y,0),(x,y,h),.058,.44)
        for i in range(1,9):tube('cement',(x,y,i),(x,y,i+.05),.072,.79)
    for y in [0,11]:
        quad('metal',[(0,y,9.12),(14.18 if not y else 12,y,9.12),(14.18 if not y else 12,5.5,10.55),(0,5.5,10.55)],9,5)
        tube('cement',(14.16 if not y else 12,y,9.12),(14.16 if not y else 12,5.5,10.55),.092,.47)
        X=12 if y else 14
        quad('lime',[(X,y,9.1),(X,5.5,9.1),(X,5.5,10.55),(X,y,9.1)],2,1)
    box('lime',12,6,6.1,.42,3.5,2.33,1,2)
    for y in [6.61,8.07]:
        box('plain',12.42,y,7.37,.024,.62,.39,.09)
        box('cement',12.41,y-.05,7.79,.23,.73,.05)
    for y in [-4,-3.5,-3]:tube('plain',(-27,y,11),(42,y,12),.012,.12)
    for j in range(22):
        def pt(i):return (-5+i,-1.2,6.3-.26*i+.006*i*i)
        tube('plain',pt(j),pt(j+1),.016,.12)
    box('rough',14,-.31,2.84,1.08,11.38,.36,1,1.8)
    box('rough',15.07,5.1,3.2,.04,5.9,2.79,1,2)
    box('rough',12,5.1,5.94,3.13,5.95,.16,1,2)
    box('lime',12.23,5.8,6.1,2.87,3.78,2.34,1,2.4)
    for y in [6.61,8.07]:
        box('plain',15.1,y,7.37,.024,.62,.39,.09)
        box('cement',15.1,y-.05,7.79,.23,.73,.05)
        for t in (y-.04,y+.67):tube('cement',(15.24,t,7.84),(15.24,y+.31,7.99),.033)
    frame_side=15.12
    box('rough',frame_side,6.13,3.94,.09,1.36,1.51)
    box('door',15.22,6.23,4.04,.04,1.16,1.31)
    tube('cement',(15.17,5.57,1.37),(15.17,5.57,6.13),.062,.61)
    tube('cement',(15.23,5.58,1.19),(15.23,7.42,1.19),.38,.92,None,32)
    for x,y,z in [(14.58,10.79,5.18),(11.78,11.17,5.34),(16,0,2.38)]:
        box('metal',x-.1,y-.1,z-.04,.2,.2,.05)
        box('bulb',x-.055,y-.055,z-.17,.11,.11,.13)
