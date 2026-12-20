"""Décor orbital. L'axe Z de l'ouverture reste libre jusqu'à la chambre."""
from math import sin,cos,pi,tau,atan2,hypot,radians,exp
from random import Random
from pathlib import Path
from panda3d.core import Vec4,Vec3,Shader,TransparencyAttrib,ColorBlendAttrib
from model import quad,flush

FIRST, ARRIVAL, READY = 10, 55, 71
INTERVAL = 5.5

def smooth(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)

def polar(r,z,a):
    return r*cos(a),r*sin(a),z

def band(r,z,R,Z,tint,material='plain',n=192,gap=0,start=0,end=tau):
    for i in range(n):
        a=start+(end-start)*i/n
        b=a+(end-start)*(1-gap)/n
        quad(material,[polar(r,z,a),polar(R,Z,a),polar(R,Z,b),polar(r,z,b)],1,1,tint)

def carrier(root):
    rng=Random(87)
    # Continuous exterior, return lip, inner landing and vault
    profile=[(3,0),(3.3,-.4),(4.2,-.4),(4.4,-.17),(5,-.17),(5.5,.4),
        (8,.8),(9,1.3),(13,1.7),(14,2.4),(19,2.9),(21,3.8),(26,4.4),
        (27,5),(30,5.55),(30.4,6),(30,6.42),(25,7.6),(14,9.3),
        (11,11.2),(8,12),(0,12.4),(0,11.8),(3,11.6),(7,10.8),
        (9,9.6),(10,8.4),(10,6),(9,4.8),(7.5,4.1),(3,4),(3,0)]
    for i,((r,z),(R,Z)) in enumerate(zip(profile,profile[1:])):
        band(r,z,R,Z,.35+.21*sin(i*3.1+1.1))
    for r,z,R,Z,n in [(5.6,.33,7.96,.72,48),(9,1.19,12.9,1.59,78),
                        (14.1,2.28,18.9,2.78,108),(21,3.66,25.9,4.25,144),
                        (9.94,6,9.94,8.4,64),(3.1,4.03,7.4,4.13,64),(7,10.69,9,9.49,48)]:
        for i in range(n):
            a=tau*i/n
            b=a+tau*.95/n
            band(r,z,R,Z,rng.uniform(.31,.77),n=3,start=a,end=b)
            if i%4!=0:
                band(r,z-.026,r+(R-r)*rng.uniform(.08,.72),z+(Z-z)*.12-.026,
                     (.22,.64,.85) if i%13 else (1,.61,.23),'bulb',1,0,a,a+.036/n*64)
    for r,z,w in [(3.05,-.27,.14),(4.44,-.21,.16),(8.44,.95,.1),(13.28,1.8,.12),
                  (19.57,3.1,.07),(26.42,4.58,.13),(29.87,5.48,.13),
                  (3.03,4.05,.08),(7.42,4.13,.09),(2.4,11.49,.18)]:
        band(r,z,r+w,z,(.48,.92,1),'bulb',192,.025)
    for i in range(7):
        band(2.98,.2+i*.55,2.98,.28+i*.55,(.38,.83,1),'bulb',96,.05)
    for n,r,z in [(240,30.34,6),(192,27.7,5.02),(128,20.1,3.21),(96,9.9,7.6)]:
        for i in range(n):
            a=i*tau/n
            for j in range(3):
                if rng.random()<.32:continue
                h=z+j*.082
                band(r,h,r,h+.045,(1,.69,.36) if i%7 else (.46,.92,1),'bulb',1,0,a,a+3.9/n)
    for i in range(24):
        a=i*tau/24
        band(9.54,5.7,9.54,9,(.38,.83,1),'bulb',1,0,a,a+.012)
        band(9.52,5.1,9.52,9.05,.68,n=4,start=a+.023,end=a+.116)
    flush(root)

def escort(root,variant):
    # Swept double hulls with a negative space between the two spines
    for side in (-1,1):
        def point(i,j):
            q=i/64
            a=tau*j/24
            f=sin(pi*q)**.67
            y=(1.1+(2.6+variant)*sin(pi*q)**2)*(1-q*.88)
            return ((q-.5)*27,side*(y+f*(1.9+.38*variant)*cos(a)),
                    f*1.35*sin(a)+variant*.55*cos(pi*q)+.7*sin(q*pi*2))
        for i in range(64):
            for j in range(24):
                k='bulb' if j in (12,22) or (i%5==1 and j==17) else 'plain'
                tint=(.36,.89,1) if j!=17 else (1,.62,.27)
                quad(k,[point(i,j),point(i+1,j),point(i+1,j+1),point(i,j+1)],1,1,
                     tint if k=='bulb' else .43+.18*cos(i*.53+j*.42))
    for r in (1.25,1.65):
        band(r,0,r+.12,-.14,(.87,.74,.46),'bulb',64,.05)
    flush(root)

def synth():
    import numpy as np,wave
    rate=24000
    t=np.arange(rate*12)/rate
    for name,f in [('passage',54),('veille',43),('essor',86)]:
        a=np.zeros_like(t)
        for i,m in enumerate([1,2,3,4,6,9,12]):
            a+=.26/(1+i*.68)*np.sin(tau*(f*m+i/6)*t+.8*np.sin(tau*t*(i+1)/12))
        a+=.076*np.sin(tau*(f*2+.5)*t)
        if name=='essor':a+=.08*np.sin(tau*431*t+2*np.sin(tau*t/3))
        with wave.open('assets/'+name+'.wav','wb') as w:
            w.setparams((1,2,rate,0,'NONE','NONE'))
            w.writeframes((a*30000).astype('<i2').tobytes())

def sculpt(root,kind):
    # Sections swept across a curved spine. The three craft share the carrier's panel shader.
    amber=(1,.61,.22)
    violet=(.82,.53,1)
    jade=(.36,1,.75)
    def shell(point,light,segments=72,ribs=24):
        row=None
        for i in range(segments+1):
            u=i/segments
            new=[point(u,tau*j/ribs) for j in range(ribs+1)]
            if row:
                for j in range(ribs):
                    lit=j in (0,ribs//2,ribs*3//4) or (i%6==1 and j in (14,16,20,22))
                    quad('bulb' if lit else 'plain',[row[j],new[j],new[j+1],row[j+1]],1,1,
                         light if lit else .52+.21*cos(i*.39+j*.82))
            row=new
    if kind==0:
        # Croissant, extrémités effilées et carène ventrale.
        def manta(u,a):
            v=2*u-1
            r=sin(pi*u)**.64
            return 5-12*v*v+4*r*cos(a),13*v,2*v*v+1.4*r*sin(a)
        shell(manta,amber)
        for r in (1.3,1.8):
            band(r,-1.47,r+.14,-1.52,amber,'bulb',56,.12)
    elif kind==1:
        # Une couronne elliptique à deux pistes autour d'un noyau suspendu.
        for r,h in [(8,0),(5,-1)]:
            def halo(u,a):
                b=u*tau
                d=r+.97*cos(a)
                return d*1.35*cos(b),d*sin(b),h+.85*sin(a)+.77*sin(3*b)
            shell(halo,violet,96)
        shell(lambda u,a: (3.1*cos(pi*u),2*sin(pi*u)*cos(a),1.85*sin(pi*u)*sin(a)),violet,32)
    else:
        # Nef longue et segmentée, deux nacelles décalées en hauteur.
        for side in (-1,0,1):
            def spine(u,a):
                r=sin(pi*u)**.48*(1+.12*cos(16*pi*u))
                return ((u-.5)*(34 if not side else 22)-4*abs(side),
                        side*(3+1.4*sin(pi*u))+r*cos(a)*(2.2-abs(side)),
                        1.6*abs(side)+r*sin(a)*(1.7-.58*abs(side)))
            shell(spine,jade)
    flush(root)

class Encounter:
    def __init__(self,g):
        self.g=g
        # Vegetated slopes beyond the terrace, also seen from above.
        land=g.scene.attachNewNode('Contreforts')
        for i in range(128):
            a=tau*i/128;b=tau*(i+1)/128
            def terrain(j,v):
                r=9+j*4
                return (8+r*cos(v),6+r*sin(v),-1.6-j*.66+(sin(5*v+j*.48)+cos(v*9-j*.32))*j*.24)
            for j in range(21):
                quad('earth',[terrain(j,a),terrain(j+1,a),terrain(j+1,b),terrain(j,b)],1,1,.54+.15*cos(i*.15+j*.31))
        flush(land)
        self.root=g.render.attachNewNode('Passage')
        self.root.setShader(Shader.load(Shader.SL_GLSL,'fleet.vert','fleet.frag'))
        self.root.setShaderInput('typeID',0.)
        self.root.setShaderInput('visibility',1.)
        self.master=self.root.attachNewNode('Veille')
        carrier(self.master)
        self.ships=[]
        for i in range(3):
            node=self.root.attachNewNode('Courrier')
            escort(node,i)
            self.ships.append(node)
        for i,name in enumerate(('Croissant','Couronne','Nef')):
            node=self.root.attachNewNode(name)
            sculpt(node,i)
            self.ships.append(node)
        self.ships=[self.ships[i] for i in (3,0,4,1,5,2)]
        self.field=self.root.attachNewNode('Colonne')
        band(4.5,3.21,2.86,32,(.32,.81,1),'star',96)
        flush(self.field)
        self.field.setPos(13.54,14.7,0)
        self.field.setTransparency(TransparencyAttrib.MAlpha)
        self.field.setDepthWrite(False)
        self.field.setAttrib(ColorBlendAttrib.make(ColorBlendAttrib.MAdd,ColorBlendAttrib.OIncomingAlpha,ColorBlendAttrib.OOne))
        self.field.setBin('transparent',20)
        self.dust=self.root.attachNewNode('Poussières')
        rng=Random(82)
        for i in range(520):
            a=rng.random()*tau
            r=rng.uniform(.55,4.1)
            z=rng.uniform(0,29)
            x,y,_=polar(r,z,a)
            w=rng.uniform(.004,.018)
            quad('bulb',[(x-w,y,z),(x,y+w,z+w),(x+w,y,z),(x,y-w,z-3*w)],1,1,(.65,.91,1))
        flush(self.dust)
        for name,value in [('bulb',1.),('star',2.)]:
            for n in self.root.findAllMatches('**/'+name):n.setShaderInput('typeID',value)
        self.dust.setShaderInput('typeID',3.,10)
        if not all(Path('assets/'+k+'.wav').exists() for k in ('passage','veille','essor')):synth()
        self.audio=[g.loader.loadSfx('assets/'+k+'.wav') for k in ('passage','veille','essor')]
        for s in self.audio:s.setLoop(True);s.setVolume(0);s.play()
        self.root.setShaderInput('observer',g.camera.getPos())
        self.reset()

    def reset(self):
        self.t=0.
        self.lift=None
        self.velocity=Vec3(0)
        self.tick(0)

    def skip(self):
        if self.g.paused or self.lift is not None:return
        self.t=next((v for v in (FIRST,32,ARRIVAL-1) if self.t<v),self.t)

    def tick(self,dt):
        g=self.g
        self.t+=dt
        t=self.t
        power=0
        source=Vec3(0)
        # Six reusable meshes. Finite GPU and audio load even after hours of waiting.
        fade=1-smooth((t-self.lift[0]-13)/3) if self.lift else 1
        weight=0.
        for i,ship in enumerate(self.ships):
            age=t-FIRST-i*INTERVAL
            cycle,local=divmod(age,len(self.ships)*INTERVAL)
            lane=(i+int(cycle))%3
            q=local/(32,32,32)[lane]
            if age<0 or q>=1 or fade<=0:
                ship.hide()
                continue
            ship.show()
            phase=cycle*2.39+i
            x=13.54+124*(q-.5)
            y=(17,30,44)[lane]+1.5*sin(q*pi+phase)
            # Keep even the crescent tips outside the ascending player's path.
            if self.lift:
                y+=15*smooth((t-self.lift[0])/5)
            z=(19,23,26)[lane]+.85*sin(q*tau+phase)
            ship.setPos(x,y,z)
            ship.setHpr(4*cos(q*pi+phase),6*sin(q*tau+phase),4*cos(q*tau))
            ship.setScale((.79,.73,1.05,.87,.82,1.)[i]*(1+.1*sin(phase)))
            ship.setShaderInput('visibility',float(smooth(min(q,1-q)*9)*fade))
            strength=sin(pi*q)**4*(.77+.15*cos(i))*fade
            source+=ship.getPos()*strength
            weight+=strength
        if weight>0:source/=weight
        power=min(1.05,weight*.52)
        approach=smooth((t-ARRIVAL)/16)
        presence=smooth((t-ARRIVAL)/9)
        if t>=ARRIVAL:
            self.master.show()
            self.master.setPos(13.54+34*(1-approach),14.7+61*(1-approach),32+18*(1-approach))
            self.master.setShaderInput('visibility',smooth((t-ARRIVAL)/4))
        else:self.master.hide()
        if t>=READY and self.lift is None and 11.55<=g.y<=18.3 and .7<=g.x<=19.4:
            self.lift=(t,g.x,g.y)
        elapsed=t-self.lift[0] if self.lift else 0
        strength=smooth(elapsed/2)*(1-smooth((elapsed-12)/4))
        if self.lift:
            _,x,y=self.lift
            if elapsed<=16:
                g.x=x+(13.54-x)*smooth(elapsed/11)
                g.y=y+(14.7-y)*smooth(elapsed/11)
                g.z=4.84+34.16*smooth(elapsed/16)
            else:
                move=Vec3(int('d' in g.keys)-int(bool({'q','a'}&g.keys)),
                          int(bool({'w','z'}&g.keys))-int('s' in g.keys),0)
                v=g.camera.getQuat().xform(move)
                v.z+=int('space' in g.keys)-int('shift' in g.keys)
                if v.length()>1:v.normalize()
                self.velocity+=(v*2.45-self.velocity)*(1-exp(-3*dt))
                dx=g.x-13.54+self.velocity.x*dt
                dy=g.y-14.7+self.velocity.y*dt
                scale=max(1,hypot(dx,dy)/7.6)
                g.x=13.54+dx/scale;g.y=14.7+dy/scale
                g.z=max(37.15,min(41.8,g.z+self.velocity.z*dt))
        if strength>0:
            self.field.show();self.dust.show()
            self.dust.setPos(13.54,14.7,3.2)
            self.dust.setH(elapsed*24)
        else:self.field.hide();self.dust.hide()
        self.root.setShaderInput('moment',Vec4(t,strength,elapsed,approach))
        g.scene.setShaderInput('passage',Vec4(source,power))
        g.scene.setShaderInput('arrival',Vec4(presence,approach,strength,t))
        quiet=smooth((t-ARRIVAL)/8)
        g.sounds[0].setVolume(.21*(1-.91*quiet))
        for s,(X,Y) in zip(g.sounds[1:4],[(15,4),(3,17),(19,18)]):
            s.setVolume(.24*(1-.98*quiet)/(1+.08*hypot(g.x-X,g.y-Y)))
        for s,vol in zip(self.audio,[power*(.48-.24*presence),presence*(.51-.22*strength),strength*.64]):
            s.setVolume(vol)
        self.audio[0].setBalance(.8*sin(atan2(source.x-g.x,source.y-g.y)+radians(g.h)))

