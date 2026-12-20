from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=Path('Captures')
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
photo=sorted(Path('References/Maison_Algerie').glob('0[1-5]_*.jpeg'))
for j,items in enumerate([[2,1],[4,0,3]]):
    sheet=Image.new('RGB',(1260,80+836*len(items)),'#101923')
    pen=ImageDraw.Draw(sheet)
    for x,title in [(20,'Photographie familiale'),(640,'Rendu 3D  /  PARALLÈLE')]:
        pen.text((x,14),title,'#e1caa0',font(30))
    for row,i in enumerate(items):
        for x,path in [(20,photo[i]),(640,out/f'{i+1:02}.png')]:
            sheet.paste(Image.open(path).resize((600,800),Image.Resampling.LANCZOS),(x,72+836*row))
    sheet.save(out/('Facade.jpg' if not j else 'Acces.jpg'),quality=94)
im=Image.open(out/'07.png').convert('RGB')
d=ImageDraw.Draw(im)
def pt(x,y):return (round(360+(x-9)*720/27),round(480-(y-6)*720/27))
def label(x,y,s,c='white'):
    p=pt(x,y);b=d.textbbox(p,s,font(19),anchor='mm')
    d.rounded_rectangle((b[0]-7,b[1]-7,b[2]+7,b[3]+7),4,'#101923')
    d.text(p,s,c,font(19),anchor='mm')
gold='#ffc368'
d.line([pt(x,y) for x,y in [(13.54,7.44),(13.54,14.3),(17.94,14.3),(17.94,-3),(7,-3)]],gold,5)
for x,y in [(13.54,7.44),(13.54,11),(13.54,14.3)]:
    a,b=pt(x,y);d.ellipse((a-6,b-6,a+6,b+6),gold,'black')
label(9,22,'PARALLÈLE    /    Implantation estimée')
for x,y,s in [(8.6,7.4,'1   Terrasse'),(8.6,11,'2   Porte'),(8.6,14.3,'3   Cour'),(20.3,6,'Allée'),(17.8,-1,'Portail'),(7,1,'Façade'),(7,-4.3,'Rue'),(5,17.8,'Cuve'),(15,3.8,'Jardin')]:label(x,y,s)
label(9,-9.6,'Trajet testé en jaune   ·   Vallée vers le bas',gold)
im.save(out/'Plan.png')
