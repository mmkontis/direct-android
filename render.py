"""Draw the Direct comparisons with fictional data and original vector art."""
from base64 import b64encode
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

def asset(file):
    data = (Path(__file__).parent / 'assets' / file).read_bytes()
    return 'data:image/jpeg;base64,' + b64encode(data).decode('ascii')

DEFS = f"""<defs>
<image id="sheet" width="400" height="400" xlink:href="{asset('people.jpg')}"/>
<linearGradient id="shade" x2="0" y2="1">
<stop stop-opacity=".64"/><stop offset=".18" stop-opacity="0"/>
<stop offset=".56" stop-opacity="0"/><stop offset=".83" stop-opacity=".56"/>
<stop offset="1" stop-opacity=".89"/></linearGradient>
<clipPath id="tile"><rect x="-50" y="-50" width="100" height="100"/></clipPath>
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
    'heart':'M12 21C9 18 2 14 2 8A5.5 5.5 0 0 1 12 5A5.5 5.5 0 0 1 22 8C22 14 15 18 12 21Z',
    'reply':'M19 18L21 22L15 20A9.5 9.5 0 1 1 19 18Z',
    'again':'M3 13V9Q3 6 6 6H21M17 2L21 6 17 10M21 11V15Q21 18 18 18H3L7 14M3 18L7 22',
    'music':'M9 17V5L21 2V15M9 17A3.5 3 0 1 1 2 17A3.5 3 0 1 1 9 17M21 15A3.5 3 0 1 1 14 15A3.5 3 0 1 1 21 15',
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

def tile(index):
    x,y = -50 - (index%4)*100, -50 - (index//4)*100
    return (f'<g clip-path="url(#tile)"><g transform="scale(1.035)">'
            f'<use xlink:href="#sheet" x="{x}" y="{y}"/></g></g>')

ART = [tile(i) for i in range(16)]

def avatar(i,x,y,r,ring=False):
    s = circle(x,y,r+5,'url(#ring)')+circle(x,y,r+2.3,BG) if ring else ''
    return s+group(x,y,'<g clip-path="url(#photo)">'+ART[i]+'</g>',r/50)

def status():
    return (text(22,23,'9:41',14,INK,600)
            +circle(192,17,6,'#010204')
            +path('M305 13Q314 6 323 13L314 23ZM325 23L337 11V23Z',INK)
            +box(344,12,19,10,INK,2)+box(364,15,1.8,4,INK,1)
            +box(346,14,15,6,BG,1)+box(347,15,11,4,INK,.7))

def gesture():
    return box(0,828,W,16,BG)+box(137,835,110,4,'#c7c9cc',2)

def inbox(after):
    dot = INK if after else '#fe1d37'
    s = box(0,0,W,H,BG)+status()+text(17,72,'river.studio',23,INK,700,spacing=-.6)+icon('down',149,64,16)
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
        s += tabs('plane')
    return s+gesture()

def tabs(active):
    s = box(0,771,W,60,BG)+box(0,771,W,1,TILE)
    for j,key in enumerate(['home','reels','plane','search']):
        s += icon(key,39+76*j,800,26)
    if active == 'plane':
        s += group(179,787,path('M2 4H22L15 22 10 13Z',INK)+path('M10 13L22 4',stroke=BG,sw=1.6),26/24)
    else:
        s += box(104,789,22,22,INK,5)+path('M112 795L120 800 112 805Z',BG)
        s += circle(201,791,9,'#fe1d37')+text(201,795,'2',11,INK,700,'middle')
    return s+avatar(11,344,800,12)+circle(344,820,2.7,'#fe1d37')

def reel():
    photo = f'<image width="384" height="771" preserveAspectRatio="xMidYMid slice" xlink:href="{asset("reel.jpg")}"/>'
    s = box(0,0,W,H,BG)+photo+box(0,0,W,771,'url(#shade)')+status()
    s += text(18,73,'Reels',24,INK,700)+text(94,73,'Friends',21,'#dddadd',600)
    s += icon('camera',350,65,26)
    for j,(key,value) in enumerate([('heart','1.2M'),('reply','8,719'),('again','32.7K'),('plane','240K')]):
        y=416+65*j
        s += icon(key,354,y,28,INK,1.9)+text(354,y+31,value,12,INK,600,'middle')
    for dy in (-5,0,5):
        s += circle(354,674+dy,1.6,INK)
    s += box(340,718,28,28,INK,6)+group(354,732,ART[15],.239)
    headline = text(0,0,'$1,000 BURGER?!',34,'#fff232',900,'middle',-1)
    s += '<g transform="translate(173 516) rotate(-5)">'
    s += '<g stroke="#100906" stroke-width="8" stroke-linejoin="round">'+headline+'</g>'+headline+'</g>'
    s += circle(36,673,19,INK)+group(36,673,'<g clip-path="url(#photo)">'+
            f'<image x="-85" y="-63" width="170" height="302" xlink:href="{asset("reel.jpg")}"/></g>',.36)
    s += text(63,678,'biteoftheblock',15,INK,700)
    s += '<rect x="176" y="659" rx="8" width="71" height="28" fill="none" stroke="white"/>'
    s += text(211,678,'Follow',14,INK,600,'middle')
    s += text(18,713,'Wait until you see what’s inside…',15,INK,500)
    s += icon('music',26,740,14)+text(42,745,'biteoftheblock · Original audio',13)
    return s+tabs('reels')+gesture()

def details(after):
    s = box(0,0,W,H,BG)+status()+icon('back',28,62,25)+avatar(0,192,132,44,not after)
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
    for j,i in enumerate([12,13,14,15,4,1]):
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
    s += text(482,991,'Mockups with AI-generated people and fictional conversations',15,'#3f4873',500,'middle')
    return s

def save(name,content,width,height,scale):
    svg = (f'<svg xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}">{DEFS}{content}</svg>')
    subprocess.run(['rsvg-convert','--zoom',str(scale),'--output',str(OUT/f'{name}.png')],
                   input=svg.encode(),check=True)

if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    save('reels-before',reel(),W,H,3)
    save('before-after',comparison(reel(),inbox(True)),964,1012,2)
    for name,draw in [('inbox',inbox),('details',details)]:
        before,after = draw(False),draw(True)
        save(f'{name}-before',before,W,H,3)
        save(f'{name}-after',after,W,H,3)
        save(name,comparison(before,after),964,1012,2)
