import game
from panda3d.core import loadPrcFileData,Filename
loadPrcFileData('', 'window-type offscreen\naudio-library-name null\nwin-size 960 540')
game.Game.cursor=lambda self:None
g=game.Game()
c=g.chapter
def snap(name):
    for _ in range(3):g.graphicsEngine.renderFrame()
    assert g.win.saveScreenshot(Filename('Captures/'+name+'.png'))
g.advance(.01);snap('Debut')
c.shortcut();g.advance(.01)
assert c.phase=='orb'
snap('Sphere')
g.use();assert c.phase=='orb'
g.keys.add('z')
for i in range(60):g.advance(.02)
g.keys.clear();g.use();g.advance(.01)
assert c.phase=='memory'
snap('Souvenir')
for _ in range(5):g.use();g.advance(.01)
assert c.phase=='flight'
snap('Bataille')
def aim(i):
    g.camera.lookAt(c.planes[i])
    g.h,g.p=g.camera.getH(),g.camera.getP()
    g.advance(.001)
    assert c.lock==i,(i,c.lock)
aim(1);c.fire();assert c.energy==100
g.use();c.fire();assert c.hits[1]==0
for i in range(310):g.advance(.04)
snap('Alerte')
g.keys.add('space')
for i in range(65):g.advance(.04)
assert c.hp==100
g.keys.clear()
for i in range(1200):g.advance(.04)
assert c.phase=='lost';snap('Echec')
g.use()
for i in [0,2,3]:
    for j in range(16):g.advance(.03)
    aim(i);g.use();c.fire();g.advance(.01)
    if i==0:snap('Impulsion')
    for j in range(25):g.advance(.03)
    aim(i);c.fire()
assert c.phase=='won',c.hits
snap('Victoire')
g.reset();g.advance(.02);assert c.phase=='home' and g.event.t<1
print('OK')
g.destroy()
