# Builds the "¿Por qué Holanda?" carousel: one small line drawing per reason.
I='var(--art-ink)'; F='var(--art-fill)'; B='var(--art-blue)'; S='var(--art-soft)'
def svg(body, label):
    return (f'<svg viewBox="0 0 240 150" role="img" aria-label="{label}" class="rcard-svg">'
            f'<g fill="none" stroke="{I}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M20 132 H220" />{body}</g></svg>')
def text(x,y,t,size=18,anchor='middle',fill=None,weight=800):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Rethink Sans, sans-serif" font-weight="{weight}" font-size="{size}" fill="{fill or I}" stroke="none">{t}</text>'

arts={}
# 1 English: two speech bubbles
arts['ingles']=svg(
 f'<path d="M44 34 h96 a12 12 0 0 1 12 12 v34 a12 12 0 0 1 -12 12 h-62 l-18 16 v-16 h-16 a12 12 0 0 1 -12 -12 v-34 a12 12 0 0 1 12 -12 z" fill="{F}"/>'
 + text(86,70,'Hello!',20)
 + f'<path d="M128 70 h68 a10 10 0 0 1 10 10 v26 a10 10 0 0 1 -10 10 h-8 v14 l-16 -14 h-44 a10 10 0 0 1 -10 -10 v-26 a10 10 0 0 1 10 -10 z" fill="{B}"/>'
 + text(162,99,'¡Hola!',18,fill='#fff'),
 'Dos bocadillos: Hello y Hola')
# 2 University building with a ribbon "top 200"
arts['top']=svg(
 f'<path d="M60 132 V74 M84 132 V74 M108 132 V74 M132 132 V74 M156 132 V74 M180 132 V74"/>'
 f'<path d="M50 74 H190 M54 132 V122 H186 V132"/>'
 f'<path d="M46 66 L120 30 L194 66 Z" fill="{F}"/><circle cx="120" cy="52" r="6"/>'
 f'<path d="M120 30 V14 l16 5 l-16 5" fill="{B}"/>'
 f'<rect x="150" y="88" width="64" height="26" rx="13" fill="{B}"/>' + text(182,106,'TOP 200',12,fill='#fff'),
 'Edificio de universidad con la etiqueta top 200')
# 3 Calendar with a big 3 and a graduation cap
arts['anos']=svg(
 f'<rect x="72" y="36" width="96" height="88" rx="10" fill="{F}"/><path d="M72 58 H168" /><path d="M96 28 v14 M144 28 v14"/>'
 + text(120,112,'3',46,fill=B)
 + f'<path d="M150 30 l34 -12 l34 12 l-34 12 z" fill="{I}"/><path d="M164 36 v12 q20 10 40 0 v-12"/><path d="M218 30 v16"/>',
 'Calendario con un 3 y un birrete')
# 4 Grant: coins and a euro note
arts['beca']=svg(
 f'<rect x="40" y="58" width="110" height="60" rx="8" fill="{F}"/><circle cx="95" cy="88" r="16"/>' + text(95,95,'€',20)
 + f'<path d="M52 70 h10 M128 106 h10"/>'
 + ''.join(f'<ellipse cx="182" cy="{y}" rx="24" ry="8" fill="{B if i%2 else F}"/>' for i,y in enumerate([120,110,100,90,80]))
 + f'<ellipse cx="182" cy="70" rx="24" ry="8" fill="{F}"/>' + text(182,75,'€',12,fill=B),
 'Billete y monedas de euro')
# 5 Jobs: briefcase with a check badge
arts['paro']=svg(
 f'<rect x="64" y="58" width="112" height="70" rx="10" fill="{F}"/><path d="M98 58 v-12 a6 6 0 0 1 6 -6 h32 a6 6 0 0 1 6 6 v12"/><path d="M64 84 H176"/><rect x="112" y="78" width="16" height="12" rx="3" fill="{B}"/>'
 f'<circle cx="182" cy="52" r="20" fill="{B}"/><path d="M172 52 l7 7 l13 -14" stroke="#fff"/>',
 'Maletín de trabajo con un check')
# 6 Bachillerato: diploma with a check, arrow to a door
arts['bachi']=svg(
 f'<path d="M40 34 h70 l16 16 v74 h-86 z" fill="{F}"/><path d="M110 34 v16 h16"/>'
 + text(83,70,'BACHILLER',11) + f'<path d="M54 84 h58 M54 96 h58 M54 108 h40"/>'
 + f'<path d="M140 84 h22 m-8 -8 l8 8 l-8 8"/>'
 + f'<circle cx="196" cy="84" r="22" fill="{B}"/><path d="M185 84 l8 8 l14 -16" stroke="#fff"/>',
 'Título de Bachiller con un check')
# 7 No cutoff grade: exam paper with 6,5 and an open door
arts['nota']=svg(
 f'<rect x="38" y="30" width="78" height="96" rx="6" fill="{F}"/><path d="M52 50 h50 M52 62 h50 M52 74 h30"/>'
 f'<circle cx="77" cy="102" r="16" fill="{B}"/>' + text(77,108,'6,5',14,fill='#fff')
 + f'<path d="M150 132 V40 H202 V132" fill="{F}"/><path d="M150 40 L176 50 V128 L150 132 Z" fill="{S}"/><circle cx="170" cy="90" r="2.5" fill="{I}"/>',
 'Examen con un 6,5 y una puerta abierta')

cards=[
 ('ingles','Inglés','Carreras en inglés','Hay cientos de grados y másteres en inglés. No necesitas hablar holandés para estudiar.'),
 ('top','11','Universidades en el top 200','Once universidades holandesas están entre las 200 mejores del mundo, y cinco entre las 100 primeras (ranking Times Higher Education 2026).'),
 ('anos','3 años','Dura el grado','En las universidades, un grado dura 3 años. En las hogescholen, más prácticas, dura 4.'),
 ('bachi','Bachiller','Tu Bachillerato español sirve','Con el título de Bachiller puedes entrar en una hogeschool, y si apruebas la selectividad (PAU), también en una universidad. Cada carrera puede pedir asignaturas concretas, como matemáticas.'),
 ('nota','Sin corte','Sin nota de corte','Muchas carreras no tienen numerus fixus. En esas, si cumples los requisitos de acceso, entras. Lo importante es elegir bien qué estudiar.'),
 ('beca','Beca','DUO, del gobierno holandés','Como estudiante de la UE puedes pedir la beca DUO si trabajas al menos 32 horas al mes en Holanda.'),
 ('paro','4 %','De paro','En enero de 2026, uno de los más bajos de la UE. La media de la eurozona era del 6,1 % (Eurostat).'),
]
lis='\n'.join(f'''      <li class="rcard"><div class="rcard-art">{arts[k]}</div><div class="rcard-body"><p class="reason-figure">{fig}</p><h3>{h}</h3><p>{p}</p></div></li>''' for k,fig,h,p in cards)
html=f'''    <div class="carousel">
      <button class="car-btn car-prev" type="button" aria-label="Anterior" aria-controls="reasons-track"></button>
      <ul class="reasons-track" id="reasons-track" tabindex="0" aria-label="Motivos para estudiar en Holanda">
{lis}
      </ul>
      <button class="car-btn car-next" type="button" aria-label="Siguiente" aria-controls="reasons-track"></button>
    </div>
'''
open('tools/reasons_carousel.html','w').write(html)
