"""Draw the Direct comparisons with fictional data and original vector art."""
from pathlib import Path
from html import escape
import subprocess

OUT = Path(__file__).parent / "screens"
W, H = 384, 844
BG, INK, SOFT, TILE = '#0c1014', '#fafafa', '#a8afb8', '#24292f'

CHATS = [
    ('June Park', 'Meet by the record shop?', '2m'),
    ('Weekend Club', 'Kit sent a photo', '8m'),
    ('Leo Chen', 'You: I’ll bring the film', '24m'),
    ('Nora Gray', 'The prints came out so well!', '45m'),
    ('Studio 14', 'Remy: The posters are up', '1h'),
    ('Rafa Costa', 'See you on the bridge', '2h'),
    ('Bea Ellis', 'You: Blue, definitely blue', '3h'),
    ('Sam Lee', 'Saved you a slice', '4h'),
    ('Kit Bell', 'Is the little café still open?', '5h'),
    ('Sunday Rides', 'Jo: Taking the river route', '6h'),
    ('Lou West', 'Found my keys!', '7h'),
]

DEFS = """<defs>
<linearGradient id="ring" x1="0" y1="1" x2=".8" y2="0">
<stop stop-color="#ffce42"/><stop offset=".35" stop-color="#ff6218"/>
<stop offset=".65" stop-color="#ff1253"/><stop offset="1" stop-color="#cc00bf"/></linearGradient>
<linearGradient id="paper" x2=".6" y2="1">
<stop stop-color="#f0f3ff"/><stop offset="1" stop-color="#c1ccfa"/></linearGradient>
<clipPath id="screen"><rect width="384" height="844" rx="29"/></clipPath>
<clipPath id="photo"><circle r="50"/></clipPath>
</defs>"""

def box(x, y, w, h, color, radius=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>'

def circle(x, y, r, color):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'

def path(d, fill='none', stroke='none', sw=1):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'

def text(x, y, label, size=15, color=INK, bold=400, anchor='start', spacing=0):
    return (f'<text x="{x}" y="{y}" font-family="Helvetica Neue, Arial, sans-serif" '
            f'font-size="{size}" font-weight="{bold}" text-anchor="{anchor}" '
            f'letter-spacing="{spacing}" fill="{color}">{escape(label)}</text>')

def group(x, y, content, scale=1):
    return f'<g transform="translate({x} {y}) scale({scale})">{content}</g>'

# Each icon sits in a 24 unit square.
ICONS = {
    'back':'M21 12H3m8-8-8 8 8 8',
    'plane':'M2 4H22L15 22 10 13ZM10 13 22 4',
    'new':'M11 4H6Q3 4 3 7V18Q3 21 6 21H17Q20 21 20 18V13M10 10 18 2 22 6 14 14 9 15ZM16 4 20 8',
    'search':'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0M15 15l6 6',
    'camera':'M4 6H7L9 3H15L17 6H20Q22 6 22 9V18Q22 21 19 21H5Q2 21 2 18V9Q2 6 4 6ZM16 13a4 4 0 1 1-8 0 4 4 0 0 1 8 0',
    'home':'M3 10 12 2 21 10V21H15V15Q12 11 9 15V21H3Z',
    'reels':'M7 3H17Q21 3 21 7V17Q21 21 17 21H7Q3 21 3 17V7Q3 3 7 3ZM3 9H21M6 3l4 6M13 3l4 6M10 12l5 3-5 3Z',
    'down':'M6 9 12 15 18 9',
    'next':'M9 6 15 12 9 18',
    'plus':'M5 12H19M12 5V19',
    'person':'M16 7a4 4 0 1 1-8 0 4 4 0 0 1 8 0M3 21Q3 14 12 14T21 21Z',
    'bell':'M3 18H21Q18 15 18 10C18 1 6 1 6 10Q6 15 3 18ZM10 21Q12 23 14 21M12 2V3',
    'flag':'M5 22V3C10 0 14 6 20 3V14C14 17 10 11 5 14',
    'palette':'M12 2C-1 2-1 22 11 22C17 22 10 15 17 15C25 15 22 2 12 2ZM7 11h.3M10 7h.3M15 7h.3M17 11h.3',
    'lock':'M6 10V8a6 6 0 1 1 12 0V10M4 10H20V21H4ZM12 14V17',
    'clock':'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 6V12L16 14',
    'file':'M5 2H14L20 8V22H5ZM14 2V8H20M9 13H16M9 17H14',
    'link':'M10 8 14 4C20-2 26 6 20 11L17 14M14 16 10 20C4 26-2 18 4 13L7 10M8 16 16 8',
}

def icon(name, x, y, size=24, color=INK, sw=1.9):
    return group(x-size/2, y-size/2, path(ICONS[name], stroke=color, sw=sw), size/24)

def portrait(sky, skin, hair, shirt, style):
    s = box(-50,-50,100,100,sky)
    if style == 0:
        s += box(-33,-39,64,96,hair,29)
    elif style == 1:
        s += circle(-9,-17,27,hair)+circle(13,-15,21,hair)
    else:
        for x,y in [(-23,7),(20,9),(-26,-13),(25,-11),(17,-25),(-12,-27),(0,-31)]:
            s += circle(x,y,16,hair)
    s += path('M-46 54 Q-40 24 -4 23 Q35 22 44 54Z',shirt)
    s += box(-11,6,22,27,skin,10)+circle(-20,0,6,skin)+circle(20,0,6,skin)
    s += box(-20,-31,40,52,skin,20)
    if style == 0:
        s += path('M-23 -4Q-4 -5 5 -25Q9 -12 23 -6Q24 -35 0 -35Q-28 -33 -23 -4Z',hair)
        s += circle(-22,6,3,'#ffde6e')+circle(21,6,3,'#ffde6e')
    else:
        s += path('M-22 -3L-25 -26Q5 -45 24 -26L21 -4L14 -19Q-13 -10 -17 -16Z',hair)
    s += circle(-5,-1,2,'#241f30')+circle(11,-1,2,'#241f30')
    s += path('M0 10q5 4 9-1',stroke='#502129',sw=1.8)
    if style == 1:
        s += path('M-14 -1a8 8 0 1 0 16 0 8 8 0 1 0-16 0M6 -1a8 8 0 1 0 16 0 8 8 0 1 0-16 0M2 -1H6',stroke='#241f30',sw=2.3)
    return s

def landscape(sky, sun, ridge, land):
    return (box(-50,-50,100,100,sky)+circle(14,-17,17,sun)
            +path('M-50 10 -20 -21 20 25 50 -11V50H-50Z',ridge)
            +path('M-50 18Q-20 28 9 10T50 0V50H-50Z',land)
            +path('M20 5C-21 26 40 14 -5 50H-25C33 18-30 26 20 5',sun))

def flower(bg, petals, center):
    s = box(-50,-50,100,100,bg)
    for angle in range(0,360,45):
        s += f'<g transform="rotate({angle})"><ellipse cy="-23" rx="11" ry="20" fill="{petals}"/></g>'
    return s+circle(0,0,15,center)

ART = [
    portrait('#8d95ff','#ffc397','#241e38','#fb5c44',0),
    landscape('#ff9767','#fff09b','#db3c36','#47286f'),
    portrait('#ffdba3','#dc8e62','#281e29','#2964eb',1),
    portrait('#7ec9be','#a65335','#311936','#ffe78a',2),
    flower('#252b56','#fbc0e4','#ff5127'),
    portrait('#99caf8','#f2a270','#7b3827','#182548',2),
    portrait('#ffb4c6','#ffe0c0','#a3381b','#a23564',0),
    portrait('#a4d5ba','#b1664e','#191531','#e9733e',1),
    portrait('#d9b8fb','#ffe1b9','#923420','#7955f4',2),
    landscape('#b6e2fc','#ffecae','#13838d','#192f5b'),
    flower('#d9e85c','#f66139','#26233d'),
    portrait('#ffde81','#f6a778','#352c27','#53796d',1),
]

def avatar(i,x,y,r,ring=False):
    s = circle(x,y,r+5,'url(#ring)')+circle(x,y,r+2.3,BG) if ring else ''
    return s+group(x,y,'<g clip-path="url(#photo)">'+ART[i]+'</g>',r/50)

def status():
    return (box(0,0,W,H,BG)+text(22,23,'9:41',14,INK,600)
            +circle(192,17,6,'#010204')
            +path('M305 13Q314 6 323 13L314 23ZM325 23L337 11V23Z',INK)
            +box(344,12,19,10,INK,2)+box(364,15,1.8,4,INK,1)
            +box(346,14,15,6,BG,1)+box(347,15,11,4,INK,.7))

def gesture():
    return box(0,828,W,16,BG)+box(137,835,110,4,'#c7c9cc',2)

def inbox(after):
    dot = INK if after else '#fe1d37'
    s = status()+text(17,72,'river.studio',23,INK,700,spacing=-.6)+icon('down',149,64,16)
    s += circle(166,64,3.8,dot)+icon('new',349,63,26)
    s += box(15,96,354,39,TILE,20)+icon('search',37,115,19,SOFT)
    s += text(55,121,'Search',16,SOFT)
    if not after:
        for j,(k,label,note) in enumerate([(11,'Your note','Note…'),(3,'Nora','That sunset!'),(0,'June','Film night?'),(5,'Rafa','On my way')]):
            x=51+94*j
            s += avatar(k,x,219,31,j in (1,2))
            s += box(x-41,157,82,32,'#30353b',14)+circle(x-16,189,4,'#30353b')+circle(x-10,196,2.4,'#30353b')
            s += text(x,177,note,12,INK if j else SOFT,400,'middle')
            s += text(x,270,label,12,INK if j else SOFT,400,'middle')
    y = 150 if after else 303
    for x,w,label,selected in [(16,73,'Primary',True),(96,84,'General',False),(187,95,'Requests',False)]:
        s += box(x,y,w,33,'#f1f3f5' if selected else TILE,17)
        s += text(x+w/2-(0 if selected else 6),y+22,label,13,BG if selected else INK,600,'middle')
        if not selected:
            s += circle(x+w-14,y+16.5,3.5,dot)
    for j,(name,msg,age) in enumerate(CHATS):
        cy=y+81+70*j
        if cy-34>H:
            break
        unread = j in (0,1,7)
        s += avatar(j,46,cy,26,not after and j in (0,2,3,6))
        s += text(89,cy-3,name,16,INK,700 if unread else 500)
        s += text(89,cy+18,f'{msg} · {age}',14,INK if unread else SOFT,600 if unread else 400)
        if unread:
            s += circle(323,cy,4,'#438aff')
        s += icon('camera',354,cy,22,SOFT,1.65)
    if not after:
        s += box(0,771,W,60,BG)+box(0,771,W,1,TILE)
        for j,key in enumerate(['home','reels','plane','search']):
            s += icon(key,39+76*j,800,26)
        s += group(179,787,path('M2 4H22L15 22 10 13Z',INK)+path('M10 13L22 4',stroke=BG,sw=1.6),26/24)
        s += avatar(11,344,800,12)+circle(344,820,2.7,dot)
    return s+gesture()

def details(after):
    s = status()+icon('back',28,62,25)+avatar(0,192,132,44,not after)
    s += text(192,207,CHATS[0][0],22,INK,700,'middle',-.45)
    s += text(192,230,'june.in.print',14,SOFT,400,'middle')
    actions = [('person','Profile'),('search','Search'),('bell','Mute'),('plus','Add')]
    if after:
        actions = actions[1:]
    for j,(key,label) in enumerate(actions):
        x=192+82*(j-(len(actions)-1)/2)
        s += circle(x,278,24,TILE)+icon(key,x,278,23)
        s += text(x,323,label,13,INK,500,'middle')
    s += box(0,346,W,1,TILE)
    rows = [('palette','Theme'),('clock','Disappearing messages'),
            ('lock','Privacy and safety'),('file','Files'),('link','Links')]
    for j,(key,label) in enumerate(rows):
        y=381+j*55
        s += icon(key,31,y,23)+text(60,y+5,label,16)+icon('next',356,y,18,SOFT)
        if j==1:
            s += text(333,y+5,'Off',15,SOFT,400,'end')
    s += box(0,637,W,1,TILE)+text(19,674,'Shared media',17,INK,700)
    s += text(364,674,'See all',14,'#96acff',600,'end')
    for j,i in enumerate([1,4,9,10,9,1]):
        s += group(63.5+128.5*(j%3),757+128.5*(j//3), ART[i],1.27)
    return s+gesture()

def device(x, y, screen):
    shadow = ''.join(f'<g opacity=".018">{box(-i/2, i/6, W+i, H+i/2, "#1a2044", 31+i/2)}</g>'
                     for i in range(10,44,2))
    case = box(-6,-6,W+12,H+12,'#45495b',35)+box(-5,-5,W+10,H+10,'#010204',34)
    return group(x,y,shadow+case+'<g clip-path="url(#screen)">'+screen+'</g>')

def comparison(before,after):
    ink = '#161932'
    s = box(0,0,964,1012,'url(#paper)')
    for x,label,app,screen in [(60,'Before','Instagram',before),(520,'After','Direct',after)]:
        s += text(x,64,label,35,ink,700,spacing=-1.3)
        s += text(x+W,62,app,19,ink,500,'end',-.3)
        if app == 'Direct':
            s += icon('plane',x+W-68,55,22,ink,2.1)
        s += device(x,102,screen)
    s += path('M467 51H497M486 40L497 51 486 62',stroke='#505ec5',sw=3)
    s += text(482,991,'Illustrated mockups with fictional conversations',15,'#3f4873',500,'middle')
    return s

def save(name,content,width,height,scale):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}">{DEFS}{content}</svg>')
    subprocess.run(['rsvg-convert','--zoom',str(scale),'--output',str(OUT/f'{name}.png')],
                   input=svg.encode(),check=True)

if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for name,draw in [('inbox',inbox),('details',details)]:
        before,after = draw(False),draw(True)
        save(f'{name}-before',before,W,H,3)
        save(f'{name}-after',after,W,H,3)
        save(name,comparison(before,after),964,1012,2)
