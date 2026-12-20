import sys,os,time
from pathlib import Path
os.chdir(Path(__file__).parent)
sys.path.insert(0,str(Path('runtime').absolute()))
from outside import *
import interior as home
from fleet import Encounter
from chapter import Chapter
from direct.showbase.ShowBase import ShowBase
capture='--capture' in sys.argv
loadPrcFileData('', '''window-title PARALLÈLE   /   L'Éveil
win-size 1280 720
sync-video true
textures-power-2 none
audio-library-name p3openal_audio
framebuffer-srgb false
show-frame-rate-meter false
''')
if capture:loadPrcFileData('','window-type offscreen\nwin-size 720 960\naudio-library-name null')
START=(14.55,.61,-21,39)
walls=[(-1.7,-.15,15.08,-.13),(-1.7,0,-.08,11),(15.1,-.15,16.33,10.76),(19.39,-1.7,20.1,11),
(0,11,.48,20),(19.56,11,20,20),(0,18.48,20,20),(-2,-8,13.8,-7.59),(1.2,17.7,1.9,18.3),
(15.96,-.2,16.35,1.7),(19.33,15.65,20,16.4),(3.65,-7.36,4.35,-6.64)]
def floor(x,y):
    if x<=15.1 and y>0:return 3.2
    return min(3.2,max(0,y*3.2/11))
def hit(x,y,doors):
    if home.blocked(x,y) or doors.collision(x,y):return True
    if not (-1.6<x<19.68 and -10.5<y<19.7):return True
    for a,b,c,d in walls:
        if (x-min(c,max(a,x)))**2+(y-min(d,max(b,y)))**2<.24**2:return True
    for X,U,V in [(16.22,1.12,.99),(19.58,-.86,-1.42)]:
        f=max(0,min(1,((x-X)*U+y*V)/(U*U+V*V)))
        if hypot(x-X-f*U,y-f*V)<.28:return True
    return False
def walk(x,y,dx,dy,doors):
    if not hit(x+dx,y,doors):x+=dx
    if not hit(x,y+dy,doors):y+=dy
    return x,y
def test():
    assert not home.blocked(*START[:2])
    assert len(home.doors)>=14
class Game(ShowBase):
    def __init__(self):
        super().__init__()
        self.disableMouse()
        self.setBackgroundColor(.035,.06,.105)
        self.camLens.setNearFar(.045,240)
        self.camLens.setFov(87,56)
        self.scene=render.attachNewNode('Maison')
        cache=Path('assets/site.bam')
        if cache.exists() and cache.stat().st_mtime>max(Path(p).stat().st_mtime for p in ['model.py','outside.py','prepare.py']):
            self.loader.loadModel('assets/site.bam',noCache=True).reparentTo(self.scene)
        else:
            house();outside();shadows();root=self.scene.attachNewNode('Site')
            flush(root);root.writeBamFile('assets/site.bam')
        self.rooms=self.scene.attachNewNode('Logement')
        self.rooms.setShaderInput('kind',6.)
        home.build(self.rooms)
        self.doors=home.Doors(self.rooms)
        shader=Shader.load(Shader.SL_GLSL,'light.vert','light.frag')
        self.scene.setShader(shader)
        self.scene.setShaderInput('kind',0.)
        self.scene.setShaderInput('contactMap',self.loader.loadTexture('assets/contacts.png'))
        self.scene.setShaderInput('shadeMap',self.loader.loadTexture('assets/shade.png'))
        for n in self.scene.findAllMatches('**/path'):n.setShaderInput('kind',4.)
        for n in self.scene.findAllMatches('**/earth'):n.setShaderInput('kind',4.)
        for n in self.scene.findAllMatches('**/leaves'):n.setShaderInput('kind',5.)
        for k,v in [('star',2),('bulb',3),('ridge',1),('cloud',1)]:
            for n in self.scene.findAllMatches('**/'+k):n.setShaderInput('kind',float(v))
        self.scene.setShaderInput('passage',Vec4(0))
        self.scene.setShaderInput('arrival',Vec4(0))
        self.night=1.;self.torch=0.;self.reset()
        if capture:return
        self.keys=set();self.paused=False;self.fps=False
        for k in ['z','w','s','q','a','d','arrow_left','arrow_right','arrow_up','arrow_down','shift','space']:
            self.accept(k,self.keys.add,[k]);self.accept(k+'-up',self.keys.discard,[k])
        for k,fn in [('e',self.use),('escape',self.pause),('r',self.reset),('n',self.day),('f',self.light),('f3',self.meter),('f12',self.shot)]:
            self.accept(k,fn)
        self.sounds=[self.loader.loadSfx('assets/'+k+'.wav') for k in ['wind','insect0','insect1','insect2','foot0','foot1','foot2','latch']]
        for s in self.sounds[:4]:s.setLoop(True);s.setVolume(.21);s.play()
        from direct.gui.OnscreenText import OnscreenText
        self.prompt=OnscreenText(text='',pos=(0,-.79),scale=.049,fg=(1,.96,.85,1),shadow=(0,0,0,1),mayChange=True)
        self.event=Encounter(self)
        self.chapter=Chapter(self)
        self.accept('mouse1',self.chapter.fire)
        self.accept('f6',self.chapter.shortcut)
        self.accept('j',self.event.skip)
        self.cursor();self.taskMgr.add(self.update,'marche')
    def meter(self):
        self.fps=not self.fps;self.setFrameRateMeter(self.fps)
    def shot(self):self.win.saveScreenshot(Filename('Captures/jeu-%d.png'%time.time()))
    def light(self):self.torch=1.-self.torch
    def day(self):self.night=1.-self.night
    def reset(self):
        self.x,self.y,self.h,self.p=START
        self.z=4.84
        self.night=1.;self.torch=0.
        if hasattr(self,'event'):self.event.reset()
        if hasattr(self,'chapter'):
            self.chapter.reset();self.prompt.show();self.keys.clear()
        self.dist=0
        self.doors.reset()
        self.view((self.x,self.y,4.84),self.h,self.p)
    def view(self,pos,h,p):
        if hasattr(self,'event'):self.event.root.setShaderInput('observer',Vec3(*pos))
        self.camera.setPos(*pos);self.camera.setHpr(h,p,0)
        self.scene.setShaderInput('eye',Vec3(*pos))
        self.scene.setShaderInput('aim',self.camera.getQuat().getForward())
        self.scene.setShaderInput('night',self.night);self.scene.setShaderInput('torch',self.torch)
    def cursor(self):
        wp=WindowProperties();wp.setCursorHidden(not self.paused);self.win.requestProperties(wp)
        self.win.movePointer(0,self.win.getXSize()//2,self.win.getYSize()//2)
    def pause(self):
        self.paused=not self.paused;self.keys.clear();self.cursor()
        self.sfxManagerList[0].setActive(not self.paused)
    def use(self):
        if self.paused:return
        if self.chapter.phase!='home':
            self.chapter.use();return
        if self.event.lift:return
        k=self.doors.nearby(self.x,self.y,self.h)
        if k:
            self.doors.toggle(k,self.x,self.y)
            self.sounds[7].play()
    def update(self,task):
        if self.paused or not self.win.getProperties().getForeground():return task.cont
        dt=min(.055,globalClock.getDt())
        mx,my=self.win.getXSize()//2,self.win.getYSize()//2
        m=self.win.getPointer(0)
        k=self.keys
        self.h+=(mx-m.getX())*.115+dt*85*(('arrow_left'in k)-('arrow_right'in k))
        self.p=max(-86,min(86,self.p+(my-m.getY())*.115+dt*75*(('arrow_up'in k)-('arrow_down'in k))))
        self.win.movePointer(0,mx,my)
        self.advance(dt)
        return task.cont
    def advance(self,dt):
        if self.chapter.phase=='flight':
            self.chapter.flight(dt);return
        if self.chapter.phase in ('lost','won'):return
        if self.chapter.phase=='memory':
            self.chapter.story();return
        k=self.keys
        self.doors.tick(self.x,self.y,dt)
        a=('d'in k)-bool({'q','a'}&k);b=bool({'w','z'}&k)-('s'in k)
        speed=0 if self.event.lift else (3.25 if 'shift'in k else 1.73)*dt/max(1,hypot(a,b))
        t=radians(self.h)
        x,y=walk(self.x,self.y,speed*(a*cos(t)-b*sin(t)),speed*(a*sin(t)+b*cos(t)),self.doors)
        self.dist+=hypot(x-self.x,y-self.y)
        if self.dist>.81:
            self.dist=0;s=R.choice(self.sounds[4:7]);s.setVolume(.31);s.play()
        self.x,self.y=x,y
        for s,(X,Y) in zip(self.sounds[1:4],[(15,4),(3,17),(19,18)]):
            s.setBalance(.7*sin(atan2(X-x,Y-y)+t))
        if self.event.lift is None:self.z=floor(x,y)+1.64
        self.event.tick(dt)
        self.view((self.x,self.y,self.z),self.h,self.p)
        key=None if self.event.lift else self.doors.nearby(self.x,self.y,self.h)
        label={'A':'Terrasse A','B':'Terrasse B','C':'Hall / Couloir C','Bain':'Salle de bain'}.get(key,key)
        self.prompt.setText(('[ E ]  '+('Fermer' if self.doors.targets[key] else 'Ouvrir')+'   /   '+label) if key else '')
        self.chapter.story()
    def shots(self):
        for name,pos,target,fov,night in [
          ('01',(9.1,11.82,4.86),(11.4,19.65,4.01),67,1),
          ('02',(21.3,-9.6,1.61),(11,1.36,4.93),76,0),
          ('03',(7.4,-11.94,1.61),(7,0,4.12),66,0),
          ('04',(7,-19.94,1.65),(7,-80,5.35),60,0),
          ('05',(18.23,1.18,1.96),(14.5,10,4.77),82,0),
          ('06',(13.54,7.44,4.84),(13.54,11,5.48),77,1),
          ('07',(9,6,40),(9,6,0),0,0),
          ('08',(17.6,-7.84,1.65),(10,1,4),79,1)]:
            self.night=float(night);self.torch=float(name=='01')
            self.view(pos,0,0)
            if fov:
                self.camLens.setFov(fov,degrees(2*atan(tan(radians(fov/2))*4/3)))
                self.camera.lookAt(*target)
            else:
                orth=OrthographicLens();orth.setFilmSize(27,36);orth.setNearFar(.1,60)
                self.cam.node().setLens(orth);self.camera.setHpr(0,-90,0)
                for n in self.scene.findAllMatches('**/leaves'):n.hide()
            self.scene.setShaderInput('aim',self.camera.getQuat().getForward())
            for i in range(3):self.graphicsEngine.renderFrame()
            assert self.win.saveScreenshot(Filename('Captures/'+name+'.png'))
            self.cam.node().setLens(self.camLens)
            for n in self.scene.findAllMatches('**/leaves'):n.show()
if __name__=='__main__':
    test()
    g=Game()
    if capture:g.shots()
    else:g.run()

