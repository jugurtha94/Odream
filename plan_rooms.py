import game
from panda3d.core import loadPrcFileData,Filename,OrthographicLens
from PIL import Image,ImageDraw,ImageFont
loadPrcFileData('', 'window-type offscreen\naudio-library-name null\nwin-size 1280 1280')
game.Game.cursor=lambda self:None
g=game.Game()
g.prompt.hide()
g.night=0.
g.view((7.5,7,20),90,-90)
lens=OrthographicLens()
lens.setFilmSize(16,16)
lens.setNearFar(15,21)
g.cam.node().setLens(lens)
for _ in range(3):g.graphicsEngine.renderFrame()
assert g.win.saveScreenshot(Filename('Captures/Coupe.png'))
im=Image.open('Captures/Coupe.png').convert('RGB')
d=ImageDraw.Draw(im)
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',19)
def pos(x,y):return round(80*(1+y)),round(80*(.5+x))
def label(x,y,t,col='#fff7e6'):
    p=pos(x,y)
    a,b,c,f=d.textbbox(p,t,font=font,anchor='mm')
    d.rounded_rectangle((a-6,b-4,c+6,f+4),5,'#132334')
    d.text(p,t,col,font=font,anchor='mm')
gold='#ffc468'
def route(points):
    d.line([pos(*p) for p in points],gold,5)
route([(14.55,.61),(13.45,3.51),(9.92,3.51),(9.92,6.86),(9.54,6.86),(9.54,8.91),(13.54,8.91),(13.54,12.5)])
route([(14.55,.61),(9.92,.61),(9.92,3.51)])
for x,y,t in [(2,.71,'Balcon'),(2,3.1,'Chambre 1'),(2,6.2,'Chambre 2'),(2,9.46,'Chambre 3'),(5.85,1.93,'Chambre 4'),(5.13,9.99,'Chambre 5'),(13.1,6.64,'Chambre 6'),(6.32,6.03,'Bain'),(6.92,10.05,'WC'),(8.74,10.2,'Cuisine'),(8.58,5.25,'Salon'),(9.03,8.52,'Couloir'),(12.81,1.94,'Terrasse'),(14.25,9.75,'Hall'),(12.23,13.1,'Cour')]:label(x,y,t)
for x,y,t in [(11.16,3.51,'A'),(9.92,1.56,'B'),(11.16,8.91,'C'),(14.55,.61,'Départ'),(13.54,11,'Sortie')]:label(x,y,t,gold)
im.save('Captures/PlanInterieur.png')
g.destroy()
