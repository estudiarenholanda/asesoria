import random
random.seed(7)
W,H=1200,440
GROUND=330
out=[]
def a(s): out.append(s)
BLUEF='var(--art-blue)'; INK='var(--art-ink)'; FAINT='var(--art-faint)'; RED='var(--art-red)'; FILL='var(--art-fill)'
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 70 {W} {H-70}" class="art" role="img" aria-labelledby="art-t">')
a('<title id="art-t">Dibujo de una calle de Holanda: casas junto al canal, bicis, un barco y un molino al fondo</title>')
a(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">')
# background skyline (faint)
a(f'<g stroke="{FAINT}" stroke-width="2">')
# windmill left
mx,my=170,GROUND
a(f'<path d="M{mx-26} {my} L{mx-16} {my-120} L{mx+16} {my-120} L{mx+26} {my} Z"/>')
a(f'<path d="M{mx-20} {my-120} Q{mx} {my-150} {mx+20} {my-120}"/>')
cx,cy=mx,my-132
for ang in [(-1,-1),(1,-1),(1,1),(-1,1)]:
    dx,dy=ang
    a(f'<path d="M{cx} {cy} L{cx+dx*62} {cy+dy*62}"/>')
    # sail lattice
    a(f'<path d="M{cx+dx*20} {cy+dy*20} L{cx+dx*70+dy*-14*dx*dx} {cy+dy*70} " stroke-opacity="0"/>')
for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]:
    px,py=dy,-dx
    p1=(cx+dx*16,cy+dy*16); p2=(cx+dx*62,cy+dy*62)
    q1=(p1[0]+px*13,p1[1]+py*13); q2=(p2[0]+px*13,p2[1]+py*13)
    a(f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{q1[0]:.1f} {q1[1]:.1f} L{q2[0]:.1f} {q2[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f}"/>')
    for t in (0.33,0.66):
        u=(p1[0]+(p2[0]-p1[0])*t,p1[1]+(p2[1]-p1[1])*t)
        a(f'<path d="M{u[0]:.1f} {u[1]:.1f} l{px*13:.1f} {py*13:.1f}"/>')
a(f'<path d="M{mx-6} {my} v-22 h12 v22"/>')
# low dunes / far houses left
a(f'<path d="M20 {GROUND} q60 -18 120 0 M220 {GROUND} q50 -14 100 0"/>')
# church tower right
tx=1040
a(f'<path d="M{tx-22} {GROUND} V{GROUND-130} H{tx+22} V{GROUND}"/>')
a(f'<path d="M{tx-22} {GROUND-130} L{tx} {GROUND-200} L{tx+22} {GROUND-130}"/>')
a(f'<path d="M{tx} {GROUND-200} v-18 M{tx-6} {GROUND-212} h12"/>')
a(f'<rect x="{tx-8}" y="{GROUND-115}" width="16" height="24" rx="8"/>')
a(f'<path d="M{tx+22} {GROUND-60} h70 v60 M{tx+50} {GROUND-60} l20 -26 l20 26"/>')
a(f'<path d="M1110 {GROUND} q40 -16 80 0"/>')
a('</g>')

# canal houses
a(f'<g stroke="{INK}" stroke-width="2">')
x=340
specs=[(78,190,'step',None),(70,230,'bell',BLUEF),(88,205,'neck',None),(72,245,'step',None),(84,200,'spout',BLUEF),(76,225,'bell',None),(86,210,'step',None)]
def windows(x0,w,top,bottom,door_red):
    cols=2 if w<80 else 3
    pad=12
    ww=(w-2*pad-(cols-1)*10)/cols
    y=top+16
    while y+28 < bottom-58:
        for c in range(cols):
            wx=x0+pad+c*(ww+10)
            a(f'<rect x="{wx:.1f}" y="{y}" width="{ww:.1f}" height="28" fill="{FILL}"/>')
            a(f'<path d="M{wx:.1f} {y+12} h{ww:.1f} M{wx+ww/2:.1f} {y} v28"/>')
        y+=40
    # door + steps
    dx=x0+w/2-11
    a(f'<path d="M{dx:.1f} {bottom} v-38 a11 11 0 0 1 22 0 v38" fill="{door_red or FILL}"/>')
    a(f'<path d="M{dx-6:.1f} {bottom} h34"/>')
    # ground floor windows beside door
    a(f'<rect x="{x0+8}" y="{bottom-40}" width="{(w/2-24):.1f}" height="24" fill="{FILL}"/>')
    a(f'<rect x="{x0+w/2+16:.1f}" y="{bottom-40}" width="{(w/2-24):.1f}" height="24" fill="{FILL}"/>')
for w,h,kind,door in specs:
    top=GROUND-h
    if kind=='step':
        s=w/6
        d=f'M{x} {GROUND} V{top+30} h{s} v-10 h{s} v-10 h{s} v-10 h{s*0:.0f}'
        d=(f'M{x} {GROUND} V{top+30} h{s:.1f} v-10 h{s:.1f} v-10 h{s:.1f} v-10 h{0} '
           f'h{0} ')
        pts=f'M{x} {GROUND} V{top+30} h{s:.1f} v-10 h{s:.1f} v-10 h{s:.1f} v-10 v0 h0 v10 h{s:.1f} v10 h{s:.1f} v10 h{s:.1f} V{GROUND} Z'
        pts=pts.replace('v-10 v0 h0 v10','v-10 h0 v10')
        # fix: top step width
        pts=(f'M{x} {GROUND} V{top+30} h{s:.1f} v-10 h{s:.1f} v-10 h{s*0.5:.1f} v-10 h{s:.1f} v10 h{s*0.5:.1f} v10 h{s:.1f} v10 h{s:.1f}'
             f' V{GROUND} Z')
        # width check: s + s + .5s + s + .5s + s + s = 6s = w
        a(f'<path d="{pts}" fill="{FILL}"/>')
        wtop=top+30
    elif kind=='bell':
        pts=(f'M{x} {GROUND} V{top+40} q{w*0.12:.1f} 0 {w*0.18:.1f} -20 q{w*0.06:.1f} -20 {w*0.32:.1f} -20 '
             f'q{w*0.26:.1f} 0 {w*0.32:.1f} 20 q{w*0.06:.1f} 20 {w*0.18:.1f} 20 V{GROUND} Z')
        a(f'<path d="{pts}" fill="{FILL}"/>')
        a(f'<circle cx="{x+w/2:.1f}" cy="{top+16}" r="5"/>')
        wtop=top+40
    elif kind=='neck':
        n=w*0.3
        pts=(f'M{x} {GROUND} V{top+42} q{(w-n)/4:.1f} 0 {(w-n)/2:.1f} -22 V{top} h{n:.1f} v{22} '
             f'q{(w-n)/4:.1f} 22 {(w-n)/2:.1f} 22 V{GROUND} Z')
        a(f'<path d="{pts}" fill="{FILL}"/>')
        a(f'<rect x="{x+w/2-8:.1f}" y="{top+6}" width="16" height="12" fill="{FILL}"/>')
        wtop=top+42
    else: # spout / triangle
        pts=f'M{x} {GROUND} V{top+50} L{x+w/2:.1f} {top} L{x+w} {top+50} V{GROUND} Z'
        a(f'<path d="{pts}" fill="{FILL}"/>')
        a(f'<path d="M{x+w/2:.1f} {top} v-8 M{x+w/2:.1f} {top+18} v16"/>')
        wtop=top+50
    windows(x,w,wtop,GROUND,door)
    # flower box red dots on a few
    if False:
        fy=GROUND-82
        for i in range(4):
            a(f'<circle cx="{x+14+i*6}" cy="{fy}" r="2.6" fill="{RED}" stroke="none"/>')
    x+=w
a('</g>')

# quay line and canal
a(f'<g stroke="{INK}" stroke-width="2">')
a(f'<path d="M0 {GROUND} H{W}"/>')
a(f'<path d="M0 {GROUND+14} H{W}"/>')
for y,x0,x1 in [(370,120,300),(372,860,1080),(392,60,180),(398,420,620),(388,700,820),(414,250,420),(410,940,1120),(426,560,720)]:
    seg='M%d %d'%(x0,y)
    xx=x0
    while xx<x1:
        seg+=' q10 -4 20 0'; xx+=20
    a(f'<path d="{seg}" stroke="{FAINT}"/>')
a('</g>')

# boat with dutch flag
bx,by=600,398
a(f'<g stroke="{INK}" stroke-width="2">')
a(f'<path d="M{bx-80} {by} h160 l-18 22 h-124 Z" fill="{FILL}"/>')
a(f'<path d="M{bx-40} {by} v-18 h60 v18" fill="{FILL}"/>')
a(f'<path d="M{bx+60} {by} v-40"/>')
a(f'<rect x="{bx+60}" y="{by-40}" width="30" height="7" fill="{RED}"/>')
a(f'<rect x="{bx+60}" y="{by-33}" width="30" height="7" fill="var(--art-white)"/>')
a(f'<rect x="{bx+60}" y="{by-26}" width="30" height="7" fill="var(--art-blue)"/>')
a('</g>')

# tree, lamp, bikes on quay (left and right of houses)
a(f'<g stroke="{INK}" stroke-width="2">')
def tree(tx):
    a(f'<path d="M{tx} {GROUND} v-70 M{tx} {GROUND-40} l-14 -16 M{tx} {GROUND-52} l12 -14"/>')
    a(f'<path d="M{tx-40} {GROUND-80} q-10 -30 18 -40 q6 -30 34 -22 q26 -14 36 14 q24 10 10 34 q4 26 -26 26 q-14 14 -36 4 q-30 6 -36 -16 Z" fill="{FILL}"/>')
def lamp(lx):
    a(f'<path d="M{lx} {GROUND} v-96 M{lx-10} {GROUND} h20"/>')
    a(f'<path d="M{lx-10} {GROUND-96} h20 l-4 -18 h-12 Z" fill="{FILL}"/>')
def bike(bx,red=False):
    r=15; y=GROUND-r
    a(f'<circle cx="{bx}" cy="{y}" r="{r}"/><circle cx="{bx+44}" cy="{y}" r="{r}"/>')
    col='var(--art-blue)' if red else INK
    a(f'<path d="M{bx} {y} L{bx+18} {y-22} L{bx+38} {y-22} L{bx+44} {y} M{bx+18} {y-22} L{bx+22} {y} L{bx+38} {y-22} M{bx+22} {y} L{bx} {y}" stroke="{col}"/>')
    a(f'<path d="M{bx+16} {y-28} h8 M{bx+36} {y-22} l2 -10 h8"/>')
lamp(100); bike(135); bike(212,True); tree(322)
tree(925); lamp(1000); bike(1020,True)
a('</g>')
a('</g></svg>')
open('assets/holanda.svg','w').write('\n'.join(out))
