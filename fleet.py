"""Décor orbital. L'axe Z de l'ouverture reste libre jusqu'à la chambre."""
from math import sin,cos,pi,tau,atan2,hypot,radians,exp
from random import Random
from pathlib import Path
from panda3d.core import Vec4,Vec3,Shader,TransparencyAttrib,ColorBlendAttrib
from model import quad,flush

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
        self.ships.extend([self.ships[0].copyTo(self.root),self.ships[1].copyTo(self.root)])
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
        self.t=30 if self.t<30 else 82 if self.t<82 else max(179,self.t)

    def tick(self,dt):
        g=self.g
        self.t+=dt
        t=self.t
        power=0
        source=Vec3(0)
        for i,(ship,start) in enumerate(zip(self.ships,[30,42,58,76,88])):
            q=(t-start)/32
            if not 0<q<1:
                ship.hide()
                continue
            ship.show()
            x=13.54+135*(q-.5)
            y=41-4*i+4*sin(q*pi)
            z=23+i*2.35
            ship.setPos(x,y,z)
            ship.setHpr(0,7*sin(t*.23+i),-9+5*i)
            ship.setScale((.65,.85,1.14,1.56,1.02)[i])
            ship.setShaderInput('visibility',smooth(min(q,1-q)*9))
            strength=sin(pi*q)**2*(.64+.16*i)
            if strength>power:source=ship.getPos();power=strength
        approach=smooth((t-180)/16)
        presence=smooth((t-180)/9)
        if t>=180:
            self.master.show()
            self.master.setPos(13.54+34*(1-approach),14.7+61*(1-approach),32+18*(1-approach))
            self.master.setShaderInput('visibility',smooth((t-180)/4))
        else:self.master.hide()
        if t>=196 and self.lift is None and 11.55<=g.y<=18.3 and .7<=g.x<=19.4:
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
        quiet=smooth((t-112)/8)
        g.sounds[0].setVolume(.21*(1-.91*quiet))
        for s,(X,Y) in zip(g.sounds[1:4],[(15,4),(3,17),(19,18)]):
            s.setVolume(.24*(1-.98*quiet)/(1+.08*hypot(g.x-X,g.y-Y)))
        for s,vol in zip(self.audio,[power*.56,presence*(.51-.22*strength),strength*.64]):
            s.setVolume(vol)
        self.audio[0].setBalance(.8*sin(atan2(source.x-g.x,source.y-g.y)+radians(g.h)))

