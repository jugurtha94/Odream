from panda3d.core import (Vec3,Point2,Point3,TextNode,LineSegs,Shader,Filename,
    TransparencyAttrib,CardMaker,NodePath)
from direct.gui.OnscreenText import OnscreenText
from math import sin,cos,tau,radians,exp,atan2,degrees
from pathlib import Path
from model import quad,tube,flush
from fleet import band, ARRIVAL, READY
from random import Random

CYAN=(.43,.93,1,1)
GOLD=(1,.79,.43,1)
RED=(1,.37,.26,1)
WHITE=(.94,.97,1,1)
MEMORY=[
 ('SOUVENIR   /   01','La même terrasse. Le même ciel. Mais dans ma main,\nune bague que je n’ai jamais portée.'),
 ('SOUVENIR   /   02','Je me souviens de ces anneaux. J’ai passé vingt ans\nà les construire… dans une autre vie.'),
 ('MESSAGE   /   MA PROPRE VOIX','« Si tu me reconnais, le passage a tenu. Je suis toi,\nde l’autre côté. Je t’ai envoyé notre vaisseau. »'),
 ('TRANSMISSION   /   01','« Ils copient les chasseurs de ton monde. Au premier tir,\nchaque camp accusera l’autre. Empêche cette guerre. »'),
 ('TRANSMISSION   /   02','« Un vrai pilote est encore là-haut. Vérifie chaque signature.\nCoupe les armes des copies et récupère leur signal. »')]
def sounds():
    import numpy as np,wave
    for name,freq,end,duration in [('scan',390,1180,.46),('pulse',660,68,.4),('impact',125,37,.72),('link',218,436,2.4)]:
        t=np.arange(int(24000*duration))/24000
        a=tau*(freq*t+(end-freq)*t*t/(2*duration))
        b=(np.sin(a)+.32*np.sin(a*1.5)+.19*np.sin(a*2.003))*np.sin(t*3.14159/duration)**.6
        if name=='impact':b+=np.random.default_rng(42).normal(0,.35,len(t))*np.exp(-5*t)
        with wave.open('assets/'+name+'.wav','wb') as w:
            w.setparams((1,2,24000,0,'NONE','NONE'))
            w.writeframes((b*11500).astype('<i2').tobytes())

def crystal(root):
    for i in range(48):
        a,b=(i-24)*tau/96,(i-23)*tau/96
        band(.61*cos(a),.61*sin(a),.61*cos(b),.61*sin(b),(.14,.66,1),'plain',88)
    for i in range(6):
        n=root.attachNewNode('orbite')
        band(.73+i*.04,0,.739+i*.04,.009,(.47,.96,1),'plain',112,.11)
        flush(n);n.setHpr(60*i,25+i*21,34*i)
    root.setShader(Shader.load(Shader.SL_GLSL,'light.vert','orb.frag'))

def jet(parent):
    n=parent.attachNewNode('Aile')
    for s in [-1,1]:
        for pts,c in [
            ([(0,3,0),(s*5.7,-2.6,.15),(s*5.4,-3.35,.18),(0,-2.1,0)],(.38,.47,.59)),
            ([(s*1,-1.7,.3),(s*2,-4.8,2.3),(s*2.1,-5.35,2.3),(s*1.3,-4.85,.35)],(.26,.35,.47)),
            ([(0,-2,.1),(s*3.4,-4.9,.02),(s*2.9,-5.4,0),(0,-4,0)],(.22,.32,.45))]:
            quad('plain',pts,1,1,c)
        tube('plain',(s*.88,-4.9,0),(s*.88,1,.05),.54,.55,.31,18)
        tube('plain',(s*.88,-5.01,0),(s*.88,-4.94,0),.45,1,.43,20)
        tube('plain',(s*5.44,-3.17,.17),(s*5.44,-2.71,.15),.065,1.3)
    for y,Y,r,R,c in [(-5,-1,.49,.95,.56),(-1,2,.95,.64,.73),(2,6.1,.64,.01,.9)]:
        tube('plain',(0,y,0),(0,Y,0),r,c,R,24)
    tube('plain',(0,-.8,.66),(0,1.5,.75),.18,.16,.51,18)
    tube('plain',(0,1.5,.75),(0,3.55,.29),.51,.21,.03,18)
    flush(n)
    return n

def lines(parent,pts,color,width=2):
    seg=LineSegs();seg.setThickness(width);seg.setColor(*color)
    seg.moveTo(*pts[0])
    for p in pts[1:]:seg.drawTo(*p)
    return parent.attachNewNode(seg.create())

def cockpit(root):
    def panel(x,z,w,h,color):
        cm=CardMaker('instrument');cm.setFrame(x,x+w,z,z+h)
        a=root.attachNewNode(cm.generate());a.setColor(*color)
        a.setTransparency(TransparencyAttrib.MAlpha)
    for side in (-1,1):
        for offset in (0,.044,.058):
            lines(root,[(side*(1.71-offset),0,.87),(side*(1.55-offset),0,.58),
                (side*(1.47-offset),0,-.38),(side*(1.19-offset),0,-.72),
                (side*.84,0,-.84),(0,0,-.9)],(.06,.12,.17,1) if offset!=.058 else (.35,.74,.83,1),20 if not offset else 2)
        for i in range(17):
            z=(i-8)*.047
            lines(root,[(side*1.33,0,z),(side*(1.29 if i%4==0 else 1.31),0,z)],CYAN,1)
        lines(root,[(side*.034,0,0),(side*.067,0,0)],WHITE)
    for i in range(4):
        lines(root,[(.092*cos(i*tau/4+.22+j*.094),0,.092*sin(i*tau/4+.22+j*.094)) for j in range(13)],CYAN)
    panel(-.002,-.004,.005,.009,WHITE)
    panel(-1.06,-.991,2.12,.315,(.013,.044,.079,.9))

class Chapter:
    def __init__(self,g):
        self.g=g
        self.font=g.loader.loadFont(str(Filename.fromOsSpecific('C:/Windows/Fonts/segoeui.ttf')))
        self.font.setPixelsPerUnit(56)
        self.ui=g.aspect2d.attachNewNode('Navigation')
        self.hud=self.ui.attachNewNode('Verrière')
        cockpit(self.hud)
        card=CardMaker('Sous-titres')
        card.setFrame(-1.18,1.18,-.995,-.684)
        self.back=self.ui.attachNewNode(card.generate())
        self.back.setColor(.012,.026,.057,.84)
        self.back.setTransparency(TransparencyAttrib.MAlpha)
        self.title=self.label(0,.864,.046,CYAN)
        self.line=self.label(0,-.786,.053,WHITE)
        self.help=self.label(0,-.939,.045,GOLD)
        self.stats=self.label(0,.78,.047,WHITE)
        self.flash=self.label(0,.52,.049,GOLD)
        self.ball=g.render.attachNewNode('Mémoire')
        crystal(self.ball)
        self.sky=g.render.attachNewNode('Haute vallée')
        self.sky.setShader(Shader.load(Shader.SL_GLSL,'light.vert','valley.frag'))
        for i in range(240):
            a,b=i*tau/240,(i+1)*tau/240
            def p(t,z):return (145*sin(t),145*cos(t),z)
            quad('ridge',[p(a,-134),p(b,-134),p(b,134),p(a,134)],1,1,1)
            from model import batches
            batches['ridge'][-1]+=((i-20)/40,(i-19)/40)
        flush(self.sky)
        self.play=g.render.attachNewNode('Interception')
        rng=Random(550)
        for i in range(950):
            x,y=rng.uniform(-114,114),rng.uniform(-114,114)
            z=rng.uniform(-56,-47)
            r=rng.uniform(.035,.18)
            quad('plain',[(x-r,y,z),(x,y-r,z+.07),(x+r,y,z),(x,y+r,z-.07)],1,1,(1,.72,.36))
        flush(self.play)
        self.planes=[jet(self.play) for _ in range(4)]
        self.tags=[self.label(0,0,.042,GOLD,self.hud) for _ in self.planes]
        self.beams=[]
        if not Path('assets/link.wav').exists():sounds()
        self.sfx={k:g.loader.loadSfx('assets/'+k+'.wav') for k in ['pulse','impact','scan','link','appel'] if Path('assets/'+k+'.wav').exists()}
        for s in self.sfx.values():s.setVolume(.48)
        self.reset()
    def label(self,x,y,size,color,parent=None):
        return OnscreenText(text='',font=self.font,parent=parent or self.ui,pos=(x,y),scale=size,fg=color,
            shadow=(.003,.009,.017,1),align=TextNode.ACenter,mayChange=True)
    def sound(self,name):
        if name in self.sfx:self.sfx[name].play()
    def reset(self):
        for s in self.sfx.values():s.stop()
        self.phase='home';self.ball.setScale(1);self.page=0;self.delay=0;self.msg=''
        self.g.prompt.show();self.g.scene.show();self.g.event.root.show()
        for n in (self.sky,self.play,self.hud,self.ball):n.hide()
        for n,_ in self.beams:n.removeNode()
        self.beams.clear()
        self.g.setBackgroundColor(.035,.06,.105)
        self.text('','','');self.stats.setText('');self.flash.setText('')
    def text(self,t,l,h):
        self.back.show() if l or h else self.back.hide()
        for n,v in zip((self.title,self.line,self.help),(t,l,h)):
            if n.getText()!=v:n.setText(v)
    def notice(self,s,seconds=2.1):
        self.msg=s;self.delay=seconds
    def shortcut(self):
        if self.g.paused or self.phase!='home':return
        g=self.g
        g.event.t=READY+17;g.event.lift=(READY,13.54,14.7)
        g.x,g.y,g.z,g.h,g.p=13.54,14.7,39,0,0
        g.keys.clear();g.event.velocity=Vec3(0)
        g.view((g.x,g.y,g.z),0,0)
    def use(self):
        if self.g.paused:return
        if self.phase=='orb':
            if (self.ball.getPos()-self.g.camera.getPos()).length()>2:return
            self.phase='memory';self.page=0;self.ball.setScale(.64);self.sound('link')
            self.g.keys.clear()
        elif self.phase=='memory':
            self.page+=1
            if self.page>=len(MEMORY):self.launch()
        elif self.phase in ('lost','won'):self.launch()
        elif self.phase=='flight':self.scan()
    def story(self):
        g=self.g;e=g.event;t=e.t
        if self.phase=='memory':
            title,line=MEMORY[self.page]
            self.text(title,line,'E   ·   '+('Prendre les commandes' if self.page==4 else 'Souvenir suivant'))
            return
        if not e.lift:
            if t<12:self.text('I     /     LA TERRASSE','Je connais ce silence. C’est le début du rêve.','Souris   ·   Regarder autour de soi                 ZQSD   ·   Marcher')
            elif 21<t<29:self.text('','Ils suivent tous la même route, au-dessus de chez nous.','')
            elif 41<t<49:self.text('','D’autres les suivent. Ils passent tous au-dessus de la vallée.','')
            elif ARRIVAL+4<t<READY-2:self.text('','Celui-là ralentit. Il vient vers la maison.','')
            elif t>=READY:
                if g.y<5.12 and (g.x>11.16 or g.y<1.56):hint='Entrez au salon par A ou B. Appuyez sur E près de la porte.'
                elif g.x>11.16 and g.y>8.2:hint='Ouvrez la porte Cour et sortez sous la soucoupe.'
                elif 7.45<g.x<11.16 and g.y<7.78:hint='Traversez le salon jusqu’à la porte du couloir.'
                else:hint='Rejoignez le couloir, puis ouvrez la porte C vers le hall.'
                self.text('OBJECTIF     /     REJOINDRE LA COUR','',hint)
            else:self.text('','','')
        elif t-e.lift[0]<16:
            self.text('','Mes pieds ne touchent plus le sol…' if t-e.lift[0]<6 else '','Souris   ·   Regardez la maison s’éloigner')
        else:
            if self.phase=='home':
                self.phase='orb';self.ball.show();self.sound('appel')
            self.ball.setPos(13.54,18.3,39+.12*sin(t*2))
            self.ball.setHpr(t*14,t*9,0)
            self.ball.setShaderInput('time',float(t))
            v=self.ball.getPos()-g.camera.getPos()
            if v.length()<1.29:
                pos=self.ball.getPos()-(v.normalized() if v.length()>.001 else Vec3(0,1,0))*1.29
                g.x,g.y,g.z=pos
                e.velocity=Vec3(0)
                g.view(pos,g.h,g.p)
            close=v.length()<=2
            local=g.camera.getRelativePoint(g.render,self.ball.getPos())
            guide='Avancez vers la lumière'
            if local.y<0 or abs(local.x)>local.y*.7:guide='Tournez à '+('droite' if local.x>0 else 'gauche')
            elif abs(local.z)>local.y*.43:guide='Regardez vers le '+('haut' if local.z>0 else 'bas')
            self.text('II     /     LA SPHÈRE','« Approche. Touche-moi. »',
                'E   ·   Toucher la sphère' if close else guide+'     /     ZQSD   ·   Flotter       Espace / Maj   ·   Monter / descendre')
    def launch(self):
        g=self.g
        self.back.hide();self.phase='flight';self.t=0;self.delay=0
        self.pos=Vec3(0);self.vel=Vec3(0)
        self.hp=100;self.energy=100;self.cool=0;self.guard=False
        self.departures={};self.known=set();self.hits=[0]*4;self.lock=None
        self.nextShot=12;self.attack=None
        g.h=0;g.p=0;g.keys.clear()
        g.scene.hide();g.event.root.hide();self.ball.hide();g.prompt.hide()
        for n in (self.sky,self.play,self.hud):n.show()
        for n in self.planes:n.show()
        for n,_ in self.beams:n.removeNode()
        self.beams.clear()
        g.setBackgroundColor(.024,.062,.123)
        self.sound('link')
        self.flight(0)
    def beam(self,a,b,color):
        for size,c in [(5,color),(1.6,WHITE)]:
            self.beams.append((lines(self.play,[a,b],c,size),self.t+.19))
    def scan(self):
        if self.lock is None:self.notice('Placez un contact dans le cercle.');return
        self.known.add(self.lock);self.sound('scan')
        self.notice('Pilote humain. Laissez-le passer.' if self.lock==1 else 'Signature parallèle. Arsenal confirmé.')
    def fire(self):
        if self.g.paused or self.phase!='flight' or self.cool>0:return
        i=self.lock
        if i is None or i not in self.known:self.notice('Visez et analysez avec E avant de tirer.');return
        if i==1:self.notice('Tir bloqué. Une vie humaine à bord.');return
        if self.energy<18:self.notice('Recharge en cours…');return
        self.energy-=18;self.cool=.35;self.hits[i]+=1
        self.sound('pulse')
        target=self.planes[i].getPos()
        for s in (-1,1):
            self.beam(self.g.render.getRelativePoint(self.g.camera,Point3(s*1.6,2,-.68)),target,CYAN)
        if self.hits[i]>=2:
            self.departures[i]=(self.t,self.planes[i].getPos());self.tags[i].hide();self.lock=None
            self.notice('Arsenal neutralisé. Fragment de signal reçu.')
            if self.attack and self.attack[0]==i:self.attack=None
            if self.hits.count(2)==3:self.finish(True)
    def finish(self,won):
        for n,_ in self.beams:n.removeNode()
        self.beams.clear()
        if won:
            for i in self.departures:self.planes[i].hide()
        self.phase='won' if won else 'lost'
        self.hud.hide();self.stats.setText('');self.flash.setText('')
        self.sound('link' if won else 'impact')
        if won:
            self.text('IV     /     LE PREMIER INDICE','La patrouille rentre saine et sauve. Les trois copies ont envoyé\nle même appel vers une station cachée. Il reste à la trouver.','Mission accomplie     /     E   ·   Rejouer la bataille       R   ·   Revenir au rêve')
        else:self.text('LIAISON INTERROMPUE','Le bouclier a cédé. La sphère a conservé le dernier instant sûr.','E   ·   Reprendre le combat       R   ·   Revenir au rêve')
    def flight(self,dt):
        g=self.g;k=g.keys
        self.t+=dt;t=self.t;self.cool-=dt;self.delay-=dt
        g.p=max(-39,min(39,g.p))
        g.camera.setHpr(g.h,g.p,0)
        q=g.camera.getQuat()
        move=Vec3(int('d' in k)-int(bool(k&{'q','a'})),int(bool(k&{'w','z'}))-int('s' in k),0)
        if move.length()>1:move.normalize()
        self.vel+=(q.xform(move)*16-self.vel)*(1-exp(-2.2*dt))
        self.pos+=self.vel*dt
        if self.pos.length()>24:self.pos=self.pos.normalized()*24
        g.camera.setPos(self.pos);self.sky.setPos(self.pos)
        self.sky.setShaderInput('eye',self.pos)
        self.guard='space' in k and self.energy>1
        self.energy=min(100,max(0,self.energy+dt*(-21 if 'space' in k else 10)))
        self.lock=None
        nearest=10;best=None
        for i,(n,tag) in enumerate(zip(self.planes,self.tags)):
            if self.hits[i]==2:
                start,pos=self.departures[i]
                age=t-start
                n.setPos(pos+Vec3(age*7,age*14,age*age*6))
                n.setHpr(-28,age*24,age*40)
                if age>3:n.hide()
                continue
            u=t*.13+i*1.6
            a=(-.56,-.21,.08,.56)[i]+.19*sin(u)
            r=57+10*cos(u)
            n.setPos(r*sin(a),r*cos(a),3+8*sin(u*1.32))
            n.setHpr(90*cos(u)+95,8*sin(u),26*sin(2*u))
            pt=g.camera.getRelativePoint(g.render,n.getPos())
            xy=Point2()
            visible=g.camLens.project(pt,xy)
            x=xy.x*g.getAspectRatio();y=xy.y
            dist=(x*x+y*y)**.5
            if visible and dist<.145 and (self.lock is None or dist<nearest):
                self.lock=i;nearest=dist
            if not visible or abs(x)>1.42 or abs(y)>.57:
                tag.hide()
                if i!=1:best=pt
                continue
            tag.show();tag.setPos(x,y-.145)
            tag.setFg(GOLD if i not in self.known else CYAN if i==1 else RED)
            tag.setText(('?   ÉCHO 0'+str(i+1)) if i not in self.known else ('PATROUILLE' if i==1 else 'COPIE   '+str(2-self.hits[i])+'/2'))
        for n,end in self.beams:
            if t>end:n.removeNode()
        self.beams=[(n,end) for n,end in self.beams if t<=end]
        if t>=self.nextShot and not self.attack:
            alive=[i for i in [0,2,3] if self.hits[i]<2]
            self.attack=(alive[int(t)%len(alive)],t+2.6,Vec3(self.pos))
            self.nextShot=t+8
        if self.attack:
            i,end,aim=self.attack
            if t>=end:
                self.beam(self.planes[i].getPos(),aim+Vec3(0,0,-.7),RED)
                if (aim-self.pos).length()>6:self.notice('Tir esquivé.')
                elif self.guard:self.notice('Impact absorbé.')
                else:
                    self.hp=max(0,self.hp-20);self.sound('impact');self.notice('Impact   /   Coque endommagée')
                self.attack=None
                if self.hp<=0:self.finish(False);return
        count=self.hits.count(2)
        self.flash.setFg(RED if self.attack else CYAN)
        self.flash.setText('TIR IMMINENT    /    Esquivez ou maintenez ESPACE' if self.attack else self.msg if self.delay>0 else '')
        self.title.setText('III     /     DÉFENSE DE LA VALLÉE       •       '+str(count)+' / 3  ARSENAUX NEUTRALISÉS')
        self.stats.setText('COQUE   '+str(self.hp)+' %        ÉNERGIE   '+str(int(self.energy))+' %        '+('BOUCLIER ACTIF' if self.guard else 'VOL LIBRE'))
        if self.lock is not None:
            hint='E   ·   Analyser la signature' if self.lock not in self.known else 'Pilote humain   ·   Protégez-le' if self.lock==1 else 'Clic gauche   ·   Neutraliser les armes de la copie'
        elif best is not None:
            hint='Contact hors champ   ·   '+('Droite' if best.x>0 else 'Gauche')+('   /   Montez le viseur' if best.z>12 else '   /   Baissez le viseur' if best.z<-12 else '')
        else:hint='Centrez un appareil dans le viseur, puis appuyez sur E.'
        if self.cool>0:hint='Recharge de l’impulsion…'
        elif self.energy<18:hint='Relâchez le bouclier pour recharger.'
        self.line.setText(hint)
        self.help.setText('ZQSD   ·   Piloter       E   ·   Analyser       Clic   ·   Impulsion       Espace   ·   Bouclier')


