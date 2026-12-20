import game
from panda3d.core import loadPrcFileData,Filename
loadPrcFileData('', 'window-type offscreen\naudio-library-name null\nwin-size 960 540')
game.test()
game.Game.cursor=lambda self:None
g=game.Game()
e=g.event
def snap(name,h,p):
    g.view((g.x,g.y,g.z),h,p)
    for i in range(3):g.graphicsEngine.renderFrame()
    assert g.win.saveScreenshot(Filename('Captures/'+name+'.png'))
def at(t):
    e.t=t;e.tick(0)
at(9);assert all(s.isHidden() for s in e.ships)
for t,name in [(30,'Croissant'),(39,'Couronne'),(54,'Convoi'),(64,'Arrivee'),(51,'Nef'),(295,'Attente')]:
    at(t);snap(name,-27,34)
assert len(e.ships)==6
for t in range(11,3611):
    at(t)
    assert any(not s.isHidden() for s in e.ships),t
    assert e.master.isHidden()==(t<55)
    if t>=71:assert abs(e.master.getZ()-32)<.001 and e.lift is None
print('OK une heure de convoi simulée')
snap('Veille',0,75)
g.x,g.y,g.h=13.54,10.12,0;g.use();assert g.doors.targets["Cour"]==90
g.doors.tick(g.x,g.y,1)
g.y=11.6;e.tick(.01)
assert e.lift
old=g.z
for i in range(1,961):
    e.tick(1/60)
    if i<960:assert any(not s.isHidden() for s in e.ships)
    assert old<=g.z<=old+.06
    old=g.z
    if i==200:snap('Champ',0,76)
    if i==450:snap('Envol',142,-49)
    if i==820:snap('Seuil',0,80)
snap('Chambre',0,0)
g.keys.add('space')
for i in range(240):e.tick(1/60)
assert all(s.isHidden() for s in e.ships)
assert 41<g.z<42
g.keys.clear()
g.reset()
assert not e.lift and e.t==0 and g.z==4.84
g.pause();e.skip();assert e.t==0
g.pause()
for t in [10,32,54]:
    e.skip();assert e.t==t
g.y=14;at(70);assert not e.lift
at(71);assert e.lift
print('OK convoi, arrivée, attente, seuil, ascension, chambre, reset, pause, avance, entree anticipee')
g.destroy()
