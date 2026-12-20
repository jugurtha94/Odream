from model import *
def floor(x,y):
    if y>=11:return 3.2
    if y<=0:return 0
    if x<=15.04 and y>=5.7:return 3.2
    return y*3.2/11
def spray(x,y,z,r):
    for i in range(7):
        a=u(0,6.28);dx=r*cos(a);dy=r*sin(a);s=u(-.77,.77)*r
        quad('leaves',[(x-dx,y-dy,z-r*.81-s),(x+dx,y+dy,z-r*.81+s),(x+dx,y+dy,z+r*.81+s),(x-dx,y-dy,z+r*.81-s)],1,1,u(.56,1))
def tree(x,y,z,h):
    tube('bark',(x,y,z),(x+.1,y,z+h*.46),h*.037,1,h*.021)
    for i in range(9):
        a=i*2.4;r=h*u(.17,.34)
        p=x+cos(a)*r,y+sin(a)*r,z+h*u(.57,.93)
        tube('bark',(x+.1,y,z+h*u(.25,.44)),p,h*.017,1,.009)
        spray(*p,h*u(.18,.27))
        spray(p[0]+.23,p[1],p[2]-.18,h*.122)
def outside():
    box('path',-18,-20,-.26,48,20,.26,1,4.7)
    box('path',-12,11,2.96,34,11,.24,1,4.6)
    for a,b,k in [(14,16.16,'earth'),(16.16,19.65,'path'),(19.65,26,'earth'),(-15,0,'earth')]:
        quad(k,[(a,0,0),(b,0,0),(b,11,3.2),(a,11,3.2)],(b-a)/3,3.6)
    for i in range(45):
        y=i*.245;z=y*3.2/11
        box('cement',16.04,y,z-.12,.13,.22,.35,.76)
        box('cement',19.66,y,z-.3,.35,.257,1.94,.79,1.22)
        for j in range(7):
            box('cement',19.65,y,z+j*.227,.025,.253,.017,.32)
        spray(u(15.23,15.77),y,z+.29,u(.22,.5))
    for x in [16,19.57]:box('cement',x,-.15,0,.26,.34,2.58,1,1.7)
    for x,dx,dy in [(16.22,1.12,.99),(19.58,-.86,-1.42)]:
        for t in [-.04,.04]:
            quad('gate',[(x,t,.02),(x+dx,dy+t,.02),(x+dx,dy+t,2.18),(x,t,2.18)])
        for X,Y in [(x,0),(x+dx,dy)]:tube('metal',(X,Y,.01),(X,Y,2.2),.052)
        for z in [.02,1.06,2.18]:tube('metal',(x,0,z),(x+dx,dy,z),.045)
    for i in range(17):
        box('cement',-1.42,i*.64,0,1.42,.65,(i+1)*3.2/17,1,2)
    for x in [0,20]:
        box('stone',x,11,2.95,.49,9.3,1.54,1,1.2)
    box('stone',0,19.9,3.2,20,.51,1.05,1,1.29)
    for i in range(7):
        box('metal',16.6,18.42+i*.24,3.2,1.32,.247,.155*(i+1),1)
    for a,b in [(0,16.56),(17.96,20)]:
        box('ivy',a,19.84,3.83,b-a,.52,.62,1,2)
    for x in range(-12,33,4):
        box('ivy',x,21,3.45,4,.8,4.7,1,2.4)
        tree(x,22,4,u(6,11))
    for y in range(0,21,3):
        for x in [-3,21.5]:tree(x,y,min(y*.29,3.2),u(4.4,7.3))
    for i in range(64):
        x=u(0,20)
        spray(x,20.44,u(4.74,7.52),u(.69,1.46))
    for i in range(108):
        x=u(.2,19.8)
        if 16.3<x<18.1:continue
        spray(x,u(19.42,20),u(3.91,4.75),u(.25,.68))
    for i in range(44):
        y=u(11.5,20)
        spray(u(19.64,20.13),y,u(3.37,4.77),u(.44,1.29))
    for pos in [(14.93,4.32,1.24,2.74),(15.86,7.77,2.28,1.76),(1.54,18,3.2,5.4),(-2,-3,0,7.6),(21,-2,0,7.5),(19.7,16,3.2,4.1)]:tree(*pos)
    for x in [2,5,8,11,14,18]:
        spray(x,11.38 if x!=14 else 19,3.69,.55)
    for x,y,z in [(6.85,19.24,5.22)]:
        tube('cement',(x,y,z),(x+1.49,y,z),.46,.94,None,32)
        tube('cement',(x+.67,y,z+.45),(x+.67,y,z+.55),.14)
        for X in [x,x+.19,x+1.29,x+1.48]:
            tube('cement',(X,y,z),(X+.035,y,z),.475,.54,None,32)
        for X in [x,x+1.49]:
            for i in range(32):
                def rim(j):return (X,y+.46*cos(j*pi/16),z+.46*sin(j*pi/16))
                quad('cement',[(X,y,z),rim(i),rim(i+1),(X,y,z)],1,1,.74)
    for i in range(55):
        x=u(-6,13)
        spray(x,u(-9,-7.55),.31,u(.25,.61))
    box('earth',-12,-20,-.1,25,12,.13,1,5)
    for i in range(13):
        x=i*1.12
        tube('metal',(x,-7.59,0),(x,-7.59,1.22),.029)
        for z in [.22,.71,1.12]:tube('metal',(x,-7.59,z),(x+1.12,-7.59,z),.009)
    tube('metal',(4,-7,.01),(4,-7,1.02),.34)
    for z in [.04,.38,.72,1.01]:tube('metal',(4,-7,z),(4,-7,z+.035),.36,.71)
    for x in [-9,-3,2,12,17,23]:
        tree(x,-14,-.27,u(3.9,7.4))
    # Curved photographic horizon, open to the valley toward -Y
    for i in range(6):
        for j in range(32):
            def col(p):
                a=(i+p/32-.5)*pi/3
                return (8+125*sin(a),-125*cos(a))
            a,b=col(j),col(j+1)
            quad('ridge',[(*a,-76),(*b,-76),(*b,97),(*a,97)],1,1)
            batches['ridge'][-1]=(*batches['ridge'][-1],1-j/32,1-(j+1)/32)
    quad('cloud',[(-150,-150,95),(150,-150,95),(150,150,95),(-150,150,95)],3,3)
    for i in range(1600):
        a=u(0,6.283);h=u(.14,1.51);x=88*sin(a)*cos(h);y=88*cos(a)*cos(h);z=88*sin(h)
        r=u(.022,.103)
        quad('star',[(x-r,y,z),(x,y-r,z+r),(x+r,y,z),(x,y+r,z-r)],1,1,u(.27,.96))

