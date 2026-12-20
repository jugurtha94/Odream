import game
from panda3d.core import loadPrcFileData,Filename,OrthographicLens
from math import hypot,atan2,degrees
loadPrcFileData('', 'window-type offscreen\naudio-library-name null\nwin-size 960 540')
game.Game.cursor=lambda self:None
g=game.Game()
e=g.event
def snap(name,x,y,h,p):
    g.view((x,y,4.84),h,p)
    g.prompt.hide()
    for _ in range(3):g.graphicsEngine.renderFrame()
    assert g.win.saveScreenshot(Filename('Captures/'+name+'.png'))
    g.prompt.show()
e.t=94;e.tick(0)
snap('CielTerrasse',*game.START)
g.reset()
snap('Salon',9.55,7.37,177,-13)
snap('Couloir',10.69,8.6,88,-10)
snap('PorteC',9.19,8.8,-90,-7)
snap('TerrasseA',13.6,3.54,90,-10)
snap('Hall',13.49,8.66,17,-12)
def go(x,y):
    g.h=degrees(atan2(g.x-x,y-g.y))
    g.keys.add('z')
    for _ in range(300):
        d=hypot(x-g.x,y-g.y)
        if d<.001:break
        g.advance(min(.03,d/1.73))
    g.keys.clear()
    assert hypot(g.x-x,g.y-y)<.01,(g.x,g.y,x,y)
def use(k,h):
    g.h=h
    assert g.doors.nearby(g.x,g.y,h)==k,(k,g.doors.nearby(g.x,g.y,h))
    g.use()
    for _ in range(30):g.advance(.03)
    assert abs(g.doors.angles[k])==90,k
for start in ['B','A']:
    g.reset()
    e.t=199
    if start=='A':
        go(13.45,3.51);go(12.25,3.51);use('A',90)
    else:
        go(9.92,.61);use('B',0)
    go(9.92,3.51)
    go(9.92,6.86);go(9.54,6.86);use('Salon',0)
    go(9.54,8.91);use('C',-90)
    go(13.54,8.91);go(13.54,10);use('Cour',0)
    assert e.lift is None
    go(13.54,11.54)
    assert e.lift is None
    g.keys.add('z');g.advance(.03);g.keys.clear()
    assert e.lift
    print('OK',start,'salon > C > hall > cour')
g.reset()
from collections import deque
# Traverse the actual walkable grid with doors open, including all furnishings.
for name in game.home.doors:
    axis,f,p,w=game.home.doors[name]
    x,y=(f+.65,p+w*.5) if axis else (p+w*.5,f-.65)
    if name in ['Chambre 4','Bain','Chambre 6']:y=f+.65
    if name in ['Chambre 1','Chambre 2','Chambre 3']:x=f+.65
    g.doors.toggle(name,x,y)
g.doors.tick(g.x,g.y,1)
queue=deque([(145,6)])
seen=set()
while queue:
    i,j=queue.popleft()
    if (i,j) in seen or not (0<i<151 and 0<j<120):continue
    seen.add((i,j))
    if game.hit(i/10,j/10,g.doors):continue
    queue.extend([(i+1,j),(i-1,j),(i,j+1),(i,j-1)])
for pt in [(29,25),(29,63),(29,93),(49,19),(5*10,94),(121,71),(85,99),(69,96),(61,59),(18,7),(134,117)]:
    assert pt in seen and not game.hit(pt[0]/10,pt[1]/10,g.doors),pt
print('OK 6 chambres, cuisine, WC, salle de bain, balcon, cour')
g.destroy()

