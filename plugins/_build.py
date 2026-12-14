import re,sys,json
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','index.html')).read()
head=src[:src.find('<style')]
css=src[src.find('<style>')+7:src.find('</style>')]
hdr=src[src.find('<header class="bar">'):src.find('</header>')+9]
logo=re.search(r'<svg viewBox="40 80 1245 1040".*?</svg>',hdr,re.S).group(0)
themebtn=re.search(r'<button class="theme".*?</button>',hdr,re.S).group(0)
script=src[src.rfind('<script>'):src.rfind('</script>')+9]
PREVIEW = len(sys.argv)>1 and sys.argv[1]=='preview'

head=head.replace('content="Fernando Lituma, locoviniAUDIO: mezcla, masterización y sonido en vivo desde Ecuador. Más de 20 años de trayectoria."',
 'content="Suite locoviniAUDIO: EQ, VOZ y MASTER, las herramientas propias que Fernando Lituma creó para mezclar, masterizar y hacer sonido en vivo a su manera."')
head=head.replace('<meta property="og:title" content="locoviniAUDIO · Fernando Lituma">','<meta property="og:title" content="Suite de plugins locoviniAUDIO">')
head=head.replace('content="Mezcla, masterización y sonido en vivo. Pasión, innovación y compromiso en cada proyecto."','content="EQ, VOZ y MASTER: herramientas propias, hechas desde la mezcla real y el escenario."')
head=head.replace('https://locoviniaudio.github.io/"','https://locoviniaudio.net/plugins/"')
head=head.replace('<title>locoviniAUDIO · Mezcla, masterización y sonido en vivo</title>','<title>Suite de plugins locoviniAUDIO · EQ, VOZ y MASTER</title>')

C={'eq':'#c8a27c','din':'#c98a6b','sat':'#d9c27e','tt':'#6fa89a','res':'#e6e3dd','suav':'#b8a99a','des':'#a9a3c9','pic':'#c27f7f','aire':'#9cc3d5','gra':'#8f7fb8','est':'#7fa7c9','ext':'#8d8780','gate':'#88a86f','resp':'#9fc0a8','boca':'#d4a5a5','ruido':'#a7b5c4'}

def mods(lst, plug=''):
    out=[]
    for row in lst:
        key,name,what,use=row[:4]; img=row[4] if len(row)>4 else None
        th=(f'<button type="button" class="thumb" data-full="img/{img}.webp" data-cap="{plug} · {name}" aria-label="Ver captura grande de {name}"><img src="img/mini/{img}.webp" alt="{plug}, módulo {name}" loading="lazy"><span>Ver captura</span></button>') if img else ''
        out.append(f'''<article class="mod" style="--mc:{C[key]}">
  <h4><i></i>{name}</h4>
  <p>{what}</p>
  <p class="use"><b>En la práctica:</b> {use}</p>
  {th}
</article>''')
    return '\n'.join(out)

def specs(rows):
    return '<dl class="specs">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rows)+'</dl>'

def shot(label, chain, img=None, wh=(1295,872), cap=None):
    if img:
        fc=f'<figcaption class="shotcap">{cap}</figcaption>' if cap else ''
        return f'<figure class="shot"><div class="win"><img src="{img}" alt="{label} trabajando con música real" width="{wh[0]}" height="{wh[1]}" loading="lazy"></div>{fc}</figure>'
    chips=''.join(f'<span style="--mc:{C[k]}">{n}</span>' for k,n in chain)
    note='<em class="pv">Aquí va la captura real del plugin</em>' if PREVIEW else ''
    return f'''<figure class="shot" aria-label="{label}">
  <div class="win"><div class="tb"><i></i><i></i><i></i><span>{label}</span></div>
  <div class="chain">{chips}</div>
  <svg class="curve" viewBox="0 0 600 160" preserveAspectRatio="none" aria-hidden="true"><path d="M0 110 C60 108 90 70 140 72 S220 118 270 112 S330 40 380 52 S470 120 520 96 S580 78 600 80" fill="none" stroke="var(--latte)" stroke-width="2.5"/><path d="M0 110 C60 108 90 70 140 72 S220 118 270 112 S330 40 380 52 S470 120 520 96 S580 78 600 80 L600 160 L0 160Z" fill="var(--glow)"/></svg>
  {note}</div>
</figure>'''

EQ_MODS=[
 ('eq','EQ de precisión','Ecualizador limpio y transparente, sin color propio. Cada banda puede ser fija o dinámica, en fase natural, lineal o mixta.','recortar el “boom” de una guitarra solo cuando aparece, sin vaciar el resto de la interpretación.','eq-eq'),
 ('tt','Transiente / Tono','Separa el golpe (transiente) del cuerpo (tono) dentro de una banda y trabaja solo uno de los dos.','en guitarras de metal, bajar el tono entre 100 y 200 Hz y dejar intacto el ataque para no perder peso.','eq-transiente'),
 ('sat','Saturación por banda','Realza y satura solo la zona elegida, con 10 tipos de saturación y calidad seleccionable.','dar brillo a una voz o a unos platos saturando en lugar de ecualizar, que suena más natural.','eq-saturacion'),
 ('res','Limpiar resonancias','Detecta y suaviza resonancias molestas mientras suena. Puede cortar solo en puntos específicos o en todo el espectro.','quitar el “silbido” de una voz o el anillo de una caja sin opacar el sonido.','eq-resonancias'),
 ('suav','Suavizar agudos','Hace los agudos más dulces y menos ásperos, sin quitarles presencia.','platos o voces digitales que cansan el oído después de varias escuchas.','eq-suavizar'),
 ('des','De-esser','Controla las eses durante toda la interpretación, aunque cambien de lugar y de nivel.','voces que tienen eses suaves en una estrofa y cortantes en el coro.','eq-deesser'),
 ('pic','Control de picos','Recorta solo los picos antes del resto de la cadena: limitador, clip suave, clip duro o clip + limitador.','evitar que un grito o un golpe dispare el compresor de más.','eq-picos'),
 ('tt','Transientes y sostenido','Controla el ataque y la cola de cada golpe.','acortar la cola del bombo en rock y metal para que la mezcla respire.','eq-sostenido'),
 ('aire','Aire','Agrega brillo sedoso arriba de la mezcla, en fase lineal, sin volverse estridente.','recuperar el aire que se perdió al controlar sibilancias y resonancias.','eq-aire'),
 ('ext','Plugin externo','Carga hasta 4 plugins de otras marcas dentro de la cadena, con buscador y favoritos.','meter una puerta de ruido o un compresor favorito sin salir de la misma ventana.','eq-externo'),
]
VOZ_MODS=[
 ('pic','Picos','Primer paso de la cadena: limitador o clip + limitador para domar los picos extremos.','voces muy dinámicas que gritan de golpe.','voz-picos'),
 ('din','Dinámica por frases y palabras','Nivela la voz con volumen, no con compresión, en dos niveles: frases y palabras. Tres umbrales (central, alto y bajo) y control de colas que decaen.','que el compresor de la mezcla trabaje poco y la voz conserve su interpretación, incluso los gritos.','voz-dinamica'),
 ('gate','Gate inteligente','Silencia donde no se canta, sin comerse las respiraciones ni cortar el final de las palabras.','limpiar los espacios entre estrofas de una grabación casera.','voz-gate'),
 ('des','Sibilancia y consonantes','Detecta y controla S, P, B y T que sobresalen.','plosivas y eses que molestan antes de entrar a la mezcla.','voz-sibilancia'),
 ('resp','Respiraciones','Las encuentra solo y las deja menos presentes, sin borrarlas: una respiración natural es parte de la interpretación.','respiraciones que suenan más fuerte que la voz después de comprimir.','voz-respiraciones'),
 ('boca','Ruidos de boca','Reduce chasquidos y ruidos de saliva.','voces grabadas muy cerca del micrófono.','voz-boca'),
 ('ruido','Limpieza de ruido de fondo','Limpia ruido de fondo y de sala de grabaciones no tan profesionales.','tomas hechas en casa que necesitan sonar de estudio.','voz-limpieza'),
]
MAS_MODS=[
 ('pic','Control de picos HARD → SOFT','Clip duro y clip suave en cadena, cada uno con su umbral, pensado para el máster en vivo.','ganar nivel en el PA controlando los golpes de bombo y caja.','master-picos'),
 ('eq','EQ fijo, dinámico y saturación','Cada banda elige ser EQ normal, EQ dinámico (con AUTO que aprende la zona y recorta o realza) o saturación.','corregir la sala en tiempo real sin perseguir la mezcla con los faders.','master-eq'),
 ('tt','Transiente / Tono','Baja solo el tono de una zona sin perder el golpe.','limpiar 400–500 Hz de toda la mezcla sin que pierda peso.','master-transiente'),
 ('res','Limpiar resonancias','Actúa en todo el espectro, con puntos donde puede trabajar más o menos.','resonancias de la sala o del sistema que aparecen en ciertas canciones.','master-resonancias'),
 ('suav','Suavizar agudos','Agudos menos agresivos para el público.','sistemas brillantes o salas muy reflectivas.','master-suavizar'),
 ('des','De-esser por zona','Controla las eses de toda la mezcla; se usa en el canal Mid.','voces que cortan en el PA aun con buen EQ por canal.','master-deesser'),
 ('aire','Aire','Brillo sedoso y suave al final de la cadena.','devolver claridad después de suavizar agudos.','master-aire'),
 ('gra','Generador de graves','Dos modos: disparado por el bombo (PA con subs fuertes) o psicoacústico (PA pequeños sin mucho sub).','que el bombo se sienta en el pecho aunque el sistema sea limitado.','master-graves'),
 ('est','Estéreo','Abre un poco la imagen estéreo sin perder el centro, con los graves siempre en mono y protección de fase.','que el público escuche las dos cajas del PA, no una mezcla “mono”.','master-estereo'),
 ('ext','Plugin externo','Hasta 4 plugins de otras marcas dentro de la cadena.','sumar una herramienta específica sin otra computadora.','master-externo'),
]

GAL_MASTER=[('picos','Control de picos HARD → SOFT'),('eq','EQ dinámico con AUTO'),('transiente','Transiente / Tono en Mid'),('resonancias','Limpiar resonancias'),('suavizar','Suavizar agudos'),('deesser','De-esser por zona'),('aire','Aire'),('graves','Generador de graves'),('estereo','Estéreo'),('picos2','Control de picos al final')]
GAL_VOZ=[('picos','Picos: los golpes que pasan el techo, controlados'),('dinamica','Dinámica: frases (dorado) y palabras (morado) con sus tres umbrales'),('gate','Gate: baja poco entre frases y silencia entre bloques largos'),('respiraciones','Respiraciones: detectadas solas y menos presentes'),('sibilancia','Sibilancia: eses y plosivas marcadas una por una'),('boca','Ruidos de boca: cada chasquido marcado en verde'),('limpieza','Limpieza: ruido de fondo aprendido en las pausas')]
def gallery(gid, prefix, items, plug, wh):
    figs=''.join(f'<figure><img src="img/{prefix}-{k}.webp" alt="locoviniAUDIO {plug}, {t}" width="{wh[0]}" height="{wh[1]}" loading="lazy"><figcaption>{t}</figcaption></figure>' for k,t in items)
    return f'''<h3 class="subh2">Cada módulo, trabajando con música real</h3>
<div class="gal" id="{gid}" tabindex="0" aria-label="Capturas de los módulos de {plug}">{figs}</div>
<div class="galnav" data-g="{gid}"><button type="button" data-d="-1" aria-label="Captura anterior">←</button><button type="button" data-d="1" aria-label="Captura siguiente">→</button></div>'''

GALJS = r'''<script>
(function(){function mv(g,d){var w=g.querySelector('figure').getBoundingClientRect().width+14;g.scrollBy({left:d*w,behavior:'smooth'})}
document.querySelectorAll('.galnav').forEach(function(n){var g=document.getElementById(n.dataset.g);if(!g)return;
n.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){mv(g,+b.dataset.d)})});
g.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){mv(g,1);e.preventDefault()}if(e.key==='ArrowLeft'){mv(g,-1);e.preventDefault()}});});})();
</script>'''
LBJS = r'''<dialog class="lb" id="lb"><img alt=""><p><span></span><button type="button" aria-label="Cerrar">Cerrar ✕</button></p></dialog>
<script>
(function(){var d=document.getElementById('lb');if(!d||!d.showModal)return;var im=d.querySelector('img'),cp=d.querySelector('span');
function open(src,cap){im.src=src;im.alt=cap;cp.textContent=cap;d.showModal()}
document.querySelectorAll('.thumb').forEach(function(b){b.addEventListener('click',function(){open(b.dataset.full,b.dataset.cap)})});
document.querySelectorAll('.win img,.collage img').forEach(function(i){i.style.cursor='zoom-in';i.addEventListener('click',function(){open(i.src,i.alt)})});
d.addEventListener('click',function(e){if(e.target===d||e.target.tagName==='BUTTON')d.close()});})();
</script>'''
prev_banner = '''<div class="pvbar"><div class="wrap"><b>Vista previa para revisar</b> · Todavía no está publicada en locoviniaudio.net. Revisa textos, capturas y cómo se ve en tu celular antes de publicar.</div></div>''' if PREVIEW else ''

extra_css='''
.pvbar{background:var(--latte);color:var(--on-latte);font-size:14px}.pvbar .wrap{padding-block:10px}
.status{display:inline-flex;align-items:center;gap:8px;font-family:var(--f-mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line-strong);border-radius:999px;padding:6px 12px;margin-top:22px}
.status::before{content:"";width:8px;height:8px;border-radius:50%;background:#7fb37a;box-shadow:0 0 0 4px rgba(127,179,122,.18)}
.why{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.why div{background:var(--surface);padding:24px 22px;display:grid;gap:10px;align-content:start}
.why b{font-size:17px;font-weight:600}.why p{margin:0;color:var(--muted);font-size:15px}
.why .n{font-family:var(--f-mono);font-size:12px;color:var(--latte)}
@media (max-width:900px){.why{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:560px){.why{grid-template-columns:1fr}}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.pcard{display:grid;gap:12px;align-content:start;text-decoration:none;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:24px;position:relative;overflow:hidden}
.pcard:hover{border-color:var(--latte)}
.pcard .tag{font-family:var(--f-mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--faint)}
.pcard h3{font-family:var(--f-display);font-size:20px;letter-spacing:.06em}.pcard h3 small{display:block;font-family:var(--f-body);font-size:13px;letter-spacing:0;color:var(--latte);margin-top:6px}
.pcard p{margin:0;color:var(--muted);font-size:15px}
.pcard .go{font-size:14px;color:var(--latte);margin-top:4px}
@media (max-width:860px){.trio{grid-template-columns:1fr}}
.plug{padding-block:80px;border-bottom:1px solid var(--line);scroll-margin-top:70px}
.plug-h{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:start;margin-bottom:36px}
.plug-h h2{font-family:var(--f-display);font-size:clamp(24px,3.4vw,36px);letter-spacing:.04em;line-height:1.15}
.plug-h h2 span{color:var(--latte)}
.plug-h .lede{color:var(--muted);margin:16px 0 0;max-width:56ch}
.pts{list-style:none;margin:20px 0 0;padding:0;display:grid;gap:8px;font-size:15px}
.pts li{display:flex;gap:10px}.pts li::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--latte);margin-top:9px;flex:none}
@media (max-width:860px){.plug-h{grid-template-columns:1fr}}
.shot{margin:0}
.win{position:relative;background:var(--surface);border:1px solid var(--line-strong);border-radius:14px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.win .tb{display:flex;align-items:center;gap:6px;padding:10px 12px;border-bottom:1px solid var(--line);background:var(--surface-2)}
.win .tb i{width:9px;height:9px;border-radius:50%;background:var(--line-strong)}
.win .tb span{margin-left:8px;font-family:var(--f-display);font-size:10px;letter-spacing:.16em;color:var(--muted)}
.win .chain{display:flex;flex-wrap:wrap;gap:6px;padding:12px}
.win .chain span{font-family:var(--f-mono);font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;padding:4px 8px;border-radius:6px;border:1px solid color-mix(in srgb,var(--mc) 55%,transparent);color:var(--fg);background:color-mix(in srgb,var(--mc) 14%,transparent)}
.win .curve{display:block;width:100%;height:150px}
.win img{display:block;width:100%;height:auto}
.gal{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;scrollbar-width:thin}
.gal figure{flex:0 0 min(86%,720px);scroll-snap-align:start;margin:0;background:var(--surface);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.gal img{display:block;width:100%;height:auto}
.gal figcaption{padding:12px 16px;font-size:14px;color:var(--muted)}
.hero .wrap{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.collage{position:relative;aspect-ratio:1.25;width:100%}
.collage figure{position:absolute;margin:0;border-radius:12px;overflow:hidden;border:1px solid var(--line-strong);box-shadow:0 24px 60px rgba(0,0,0,.45);background:#0e0d0c}
.collage img{display:block;width:100%;height:auto}
.collage figcaption{position:absolute;left:10px;bottom:10px;font-family:var(--f-display);font-size:12px;letter-spacing:.16em;padding:4px 9px;border-radius:6px;background:rgba(14,13,12,.82);color:#f2ede6;border:1px solid rgba(242,237,230,.18)}
.collage .c1{width:72%;left:0;top:0;transform:rotate(-2deg)}
.collage .c2{width:64%;right:0;top:10%;transform:rotate(2deg)}
.collage .c3{width:70%;left:14%;bottom:0;z-index:2}
.collage .c2 figcaption{left:auto;right:10px;top:10px;bottom:auto}
@media (max-width:860px){.hero .wrap{grid-template-columns:1fr}.collage{max-width:560px;margin-top:30px}}
@media (max-width:560px){.status{font-size:10.5px;letter-spacing:.06em;max-width:100%}}
.pcard .pimg{display:block;width:calc(100% + 48px);margin:-24px -24px 6px;aspect-ratio:16/9;object-fit:cover;object-position:left top;border-bottom:1px solid var(--line)}
.thumb{display:block;position:relative;margin-top:6px;padding:0;border:1px solid var(--line-strong);border-radius:10px;overflow:hidden;background:#0e0d0c;cursor:zoom-in;width:100%}
.thumb img{display:block;width:100%;height:auto;transition:transform .3s}
.thumb:hover img{transform:scale(1.03)}
.thumb:hover{border-color:var(--mc)}
.thumb span{position:absolute;right:8px;bottom:8px;font-family:var(--f-mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;padding:3px 7px;border-radius:5px;background:rgba(14,13,12,.85);color:#f2ede6}
.lb{border:0;padding:0;background:transparent;max-width:96vw;max-height:94vh}
.lb::backdrop{background:rgba(0,0,0,.86)}
.lb img{display:block;max-width:96vw;max-height:86vh;border-radius:10px}
.lb p{color:#f2ede6;font-size:14px;margin:10px 2px 0;display:flex;justify-content:space-between;gap:12px}
.lb button{background:none;border:1px solid rgba(242,237,230,.3);color:#f2ede6;border-radius:8px;padding:2px 10px;cursor:pointer;font:inherit}
.win img{cursor:zoom-in}
.shotcap{margin-top:10px;font-size:13.5px;color:var(--muted)}
.galnav{display:flex;gap:8px;margin-top:12px}
.galnav button{width:44px;height:44px;border-radius:12px;border:1px solid var(--line-strong);background:var(--surface);color:var(--fg);font-size:18px;cursor:pointer}
.galnav button:hover{border-color:var(--latte)}
.win .pv{position:absolute;right:12px;bottom:10px;font-style:normal;font-family:var(--f-mono);font-size:11px;color:var(--on-latte);background:var(--latte);padding:3px 8px;border-radius:6px}
.mods{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px}
.mod{background:var(--surface);border:1px solid var(--line);border-top:3px solid var(--mc);border-radius:14px;padding:18px 20px;display:grid;gap:8px;align-content:start}
.mod h4{margin:0;font-size:16px;font-weight:600;display:flex;align-items:center;gap:10px}
.mod h4 i{width:10px;height:10px;border-radius:3px;background:var(--mc);flex:none}
.mod p{margin:0;color:var(--muted);font-size:14.5px}
.mod .use{color:var(--fg);opacity:.88;font-size:14px}.mod .use b{color:var(--latte);font-weight:600}
.subh2{font-family:var(--f-mono);font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--latte);margin:40px 0 16px}
.specs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:14px;overflow:hidden;margin:0}
.specs div{background:var(--surface);padding:14px 18px}
.specs dt{font-family:var(--f-mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--faint)}
.specs dd{margin:4px 0 0;font-size:15px}
.allm{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.allm span{font-size:14px;padding:6px 12px;border-radius:999px;border:1px solid var(--line-strong);background:var(--surface)}
.faq{display:grid;gap:10px;max-width:860px}
.faq details{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:16px 20px}
.faq summary{cursor:pointer;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:12px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--latte);font-family:var(--f-mono)}
.faq details[open] summary::after{content:"–"}
.faq p{color:var(--muted);margin:10px 0 0}
.theme{display:inline-flex;align-items:center;gap:8px;background:var(--surface);border:1px solid var(--line-strong);color:var(--fg);border-radius:999px;padding:6px 12px;font:inherit;font-size:13px;cursor:pointer;flex:none}
'''
if 'button.theme' in css or '.theme{' in css: extra_css=extra_css.replace(extra_css[extra_css.find('.theme{'):],'')

WA='https://wa.me/593992747368?text=Hola%20Fernando%2C%20vi%20tus%20plugins%20y%20quiero%20contarte%20de%20mi%20proyecto'
html=f'''{head}<style>{css}{extra_css}</style>
</head>
<body>
{prev_banner}
<header class="bar">
  <div class="wrap">
    <a class="brand" href="/" aria-label="locoviniAUDIO, volver al inicio">{logo}<span>LOCOVINIAUDIO</span></a>
    <nav class="links" aria-label="Secciones">
      <a href="/">Inicio</a>
      <a href="#eq">EQ</a>
      <a href="#voz">VOZ</a>
      <a href="#master">MASTER</a>
      <a class="cta" href="#contacto">Contacto</a>
    </nav>
    {themebtn}
  </div>
</header>

<main id="inicio">
<section class="hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">Suite de plugins locoviniAUDIO</p>
      <h1>Herramientas propias, <em>hechas desde la mezcla real</em></h1>
      <p class="lede">Después de más de 20 años mezclando, masterizando y operando sonido en vivo, decidí crear mis propias herramientas para trabajar exactamente como lo necesito. Hoy las uso en las mezclas del estudio y en el máster de los shows.</p>
      <div class="actions">
        <a class="btn pri" href="#suite">Conocer la suite</a>
        <a class="btn" href="{WA}">Mezclar mi proyecto</a>
      </div>
      <span class="status">En desarrollo · en uso real en estudio y en vivo</span>
    </div>
    <div class="collage" aria-label="Capturas de los tres plugins">
      <figure class="c1"><img src="img/voz-dinamica.webp" alt="locoviniAUDIO VOZ" width="1440" height="726"><figcaption>VOZ</figcaption></figure>
      <figure class="c2"><img src="img/master-eq.webp" alt="locoviniAUDIO MASTER" width="1295" height="872"><figcaption>MASTER</figcaption></figure>
      <figure class="c3"><img src="img/eq-saturacion.webp" alt="locoviniAUDIO EQ" width="980" height="654"><figcaption>EQ</figcaption></figure>
    </div>
  </div>
</section>

<div class="meters wrap" aria-label="La suite en cifras">
  <div class="m"><div class="led"><i class="on"></i><i class="on"></i><i class="on"></i></div><b class="mono">3</b><span>herramientas: estudio, voz y en vivo</span></div>
  <div class="m"><div class="led"><i class="on"></i><i class="on"></i><i></i></div><b class="mono">27</b><span>módulos de proceso en total</span></div>
  <div class="m"><div class="led"><i class="on"></i><i></i><i></i></div><b class="mono">0.5<small>ms</small></b><span>de latencia en el MASTER para vivo</span></div>
  <div class="m"><div class="led"><i class="on"></i><i class="on"></i><i class="on"></i></div><b class="mono">5</b><span>modos por módulo: Estéreo, L, R, Mid y Side</span></div>
</div>

<section class="sec" id="por-que">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="kicker">Por qué las hice</span><h2>Mi forma de trabajar, en una sola ventana</h2></div>
      <p>Para cada canción usaba cinco o seis plugins distintos para hacer una sola tarea. Estas herramientas reúnen esos procesos en un orden pensado para mi flujo de trabajo, para que tu música avance más rápido sin perder calidad.</p>
    </div>
    <div class="why">
      <div><span class="n">01</span><b>Calidad primero</b><p>Si un proceso tiene que elegir entre sonar mejor o responder más rápido, gana el sonido.</p></div>
      <div><span class="n">02</span><b>Mismo nivel, decisiones honestas</b><p>Ganancia automática y bypass al mismo volumen: lo que suena mejor es porque está mejor, no porque está más fuerte.</p></div>
      <div><span class="n">03</span><b>Escuchar cada paso</b><p>Cada módulo se puede prender, apagar y escuchar solo lo que agrega o quita (DELTA).</p></div>
      <div><span class="n">04</span><b>Probadas en trabajo real</b><p>Cada versión se prueba en mezclas reales del estudio y en grabaciones de shows antes de quedarse.</p></div>
    </div>
  </div>
</section>

<section class="sec" id="suite">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="kicker">La suite</span><h2>Tres herramientas, tres momentos del sonido</h2></div>
      <p>Una para preparar la voz, otra para mezclar y masterizar, y otra para el máster de los conciertos.</p>
    </div>
    <div class="trio">
      <a class="pcard" href="#voz"><img class="pimg" src="img/mini/voz-gate.webp" alt="locoviniAUDIO VOZ, módulo Gate" loading="lazy"><span class="tag">Paso 1 · Estudio</span><h3>VOZ<small>Preparar voces antes de mezclar</small></h3><p>Nivela, limpia y ordena la voz leyendo toda la toma, para que llegue a la mezcla lista para trabajar.</p><span class="go">Ver los 7 módulos →</span></a>
      <a class="pcard" href="#eq"><img class="pimg" src="img/mini/eq-transiente.webp" alt="locoviniAUDIO EQ, módulo Transiente / Tono" loading="lazy"><span class="tag">Paso 2 · Estudio</span><h3>EQ<small>Mezcla y masterización</small></h3><p>La “navaja suiza” de mezcla: ecualización, dinámica, saturación, resonancias y más, en una cadena modular.</p><span class="go">Ver los 10 módulos →</span></a>
      <a class="pcard" href="#master"><img class="pimg" src="img/mini/master-estereo.webp" alt="locoviniAUDIO MASTER, módulo Estéreo" loading="lazy"><span class="tag">En vivo</span><h3>MASTER<small>Bus máster de conciertos</small></h3><p>Lo que las consolas no traen, en el inserto del máster, con latencia casi nula. Funciona incluso sin computadora con DAW.</p><span class="go">Ver los 10 módulos →</span></a>
    </div>
  </div>
</section>

<section class="plug" id="voz">
  <div class="wrap">
    <div class="plug-h">
      <div>
        <span class="kicker">locoviniAUDIO · Paso 1</span>
        <h2>locoviniAUDIO <span>VOZ</span></h2>
        <p class="lede">Preparar una voz a mano es de lo que más tiempo toma en una mezcla. VOZ lee toda la toma dentro de Cubase y hace ese trabajo antes de cualquier ecualizador o compresor, respetando la interpretación del cantante.</p>
        <ul class="pts">
          <li>Trabaja como extensión ARA: analiza la toma de voz completa, con la ventaja de saber exactamente lo que viene.</li>
          <li>La voz sale siempre al mismo nivel promedio (−18 dB RMS donde hay voz).</li>
          <li>Bypass general al mismo volumen, para comparar con la voz original sin engañarse.</li>
        </ul>
      </div>
      {shot('locoviniAUDIO VOZ dentro de Cubase',[],'img/voz-cubase-ara.webp',(1511,812),'Dentro de Cubase: VOZ abierto en la zona inferior como extensión ARA, leyendo toda la toma.')}
    </div>
    <h3 class="subh2">Los módulos, en orden de la cadena</h3>
    <div class="mods">{mods(VOZ_MODS,'VOZ')}</div>
    <h3 class="subh2">Datos técnicos</h3>
    {specs([('Uso','Estudio · edición de voces'),('Formato','Extensión ARA (VST3)'),('Sistema','Windows · Cubase'),('Salida','−18 dB RMS promedio'),('Estado','En desarrollo, en uso real')])}
  </div>
</section>

<section class="plug" id="eq">
  <div class="wrap">
    <div class="plug-h">
      <div>
        <span class="kicker">locoviniAUDIO · Paso 2</span>
        <h2>locoviniAUDIO <span>EQ</span></h2>
        <p class="lede">Una cadena modular para mezclar y masterizar: eliges qué módulos cargar, en qué orden, y escuchas el resultado después de cada uno, igual que se trabaja en una consola o en el DAW.</p>
        <ul class="pts">
          <li>Ganancia automática siempre activa para comparar sin engañarse por el volumen.</li>
          <li>Todos los módulos en Estéreo, L, R, Mid o Side.</li>
          <li>Botón global MEZCLA / MASTERING y presets propios.</li>
          <li>Filtros pasa altos y pasa bajos rápidos, fuera de las bandas.</li>
        </ul>
      </div>
      {shot('locoviniAUDIO EQ',[],'img/eq-eq.webp',(980,654),'La cadena modular arriba: cada módulo con su color, en el orden que yo elijo.')}
    </div>
    <h3 class="subh2">Los módulos</h3>
    <div class="mods">{mods(EQ_MODS,'EQ')}</div>
    <h3 class="subh2">Datos técnicos</h3>
    {specs([('Uso','Mezcla y masterización'),('Formato','VST3'),('Sistema','Windows · Cubase'),('Fase','Natural, lineal o mixta'),('Estado','En uso en mezclas reales')])}
  </div>
</section>

<section class="plug" id="master">
  <div class="wrap">
    <div class="plug-h">
      <div>
        <span class="kicker">locoviniAUDIO · En vivo</span>
        <h2>locoviniAUDIO <span>MASTER</span></h2>
        <p class="lede">Va en el inserto del bus máster de cualquier consola y suma lo que las consolas modernas no traen: control de resonancias, EQ dinámico inteligente, generador de graves y más, con una latencia casi imperceptible.</p>
        <ul class="pts">
          <li>Aplicación independiente en Mac: no necesita Cubase ni ningún DAW.</li>
          <li>Latencia total de 0.5 ms con control de picos.</li>
          <li>Umbrales con recorrido acotado, pensados para no pasarse en pleno show.</li>
          <li>Si la interfaz de audio se desconecta, la salida se silencia sola.</li>
        </ul>
      </div>
      {shot('locoviniAUDIO MASTER',[],'img/master-graves.webp',(1295,872),'Generador de graves: el bombo se siente aunque el sistema sea limitado.')}
    </div>
    <h3 class="subh2">Los módulos, en orden de la cadena</h3>
    <div class="mods">{mods(MAS_MODS,'MASTER')}</div>
    <h3 class="subh2">Datos técnicos</h3>
    {specs([('Uso','Bus máster en vivo'),('Formato','App independiente, VST3 y AU'),('Sistema','Mac y Windows'),('Latencia','0.5 ms (24 muestras)'),('Conexión','Inserto analógico del máster')])}
  </div>
</section>

<section class="sec" id="preguntas">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="kicker">Preguntas frecuentes</span><h2>Lo que más me preguntan</h2></div>
      <p>Si tu duda no está aquí, escríbeme y la conversamos.</p>
    </div>
    <div class="faq">
      <details><summary>¿Los plugins están a la venta?</summary><p>Por ahora no. Son mis herramientas de trabajo y las sigo perfeccionando con cada mezcla y cada show. Cuando estén terminadas decidiré si las comparto; si pasa, lo anunciaré aquí y en mis redes.</p></details>
      <details><summary>¿Cómo se benefician mis canciones?</summary><p>Cada mezcla, masterización y show que hago ya pasa por estas herramientas. Me permiten trabajar más rápido en lo repetitivo y dedicar más tiempo a lo creativo de tu música.</p></details>
      <details><summary>¿Reemplazan el oído del ingeniero?</summary><p>No. Automatizan tareas repetitivas, pero cada decisión la tomo yo escuchando. Por eso todas tienen comparación al mismo nivel y la opción de escuchar solo lo que cada módulo hace.</p></details>
      <details><summary>¿En qué sistemas funcionan?</summary><p>EQ y VOZ funcionan en Windows dentro de Cubase. MASTER funciona en Mac como aplicación independiente (y como VST3/AU), y en Windows como VST3.</p></details>
      <details><summary>¿Puedo verlas funcionando?</summary><p>Voy publicando avances, capturas y videos en mi Instagram y Facebook. Si vienes al estudio o tomas clases conmigo, las ves en una sesión real.</p></details>
    </div>
  </div>
</section>

<section class="sec" id="contacto">
  <div class="wrap contact">
    <div>
      <span class="kicker">Tu proyecto</span>
      <h2>Herramientas propias al servicio de tu música</h2>
      <p>Mezcla, masterización, sonido en vivo y clases. Cuéntame qué estás preparando.</p>
    </div>
    <div class="cards">
      <a class="ccard wa" href="{WA}"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.8L4 20z"/></svg></span><span><b>WhatsApp</b><small>+593 99 274 7368</small></span><span class="go">→</span></a>
      <a class="ccard" href="/"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 11l9-7 9 7v9H5v-9"/></svg></span><span><b>Ver servicios y trabajos</b><small>locoviniaudio.net</small></span><span class="go">→</span></a>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <span class="quote">Pasión, innovación y compromiso en cada proyecto</span>
    <span>© 2026 locoviniAUDIO · Fernando Lituma López</span>
  </div>
</footer>
{script}
{LBJS}
</body>
</html>'''
out=sys.argv[2]
open(out,'w').write(html)
print(len(html), html.count('class="mod"'))
