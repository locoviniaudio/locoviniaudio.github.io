# Genera index.html (página) y el PDF descargable a partir del diseño del inicio.
# Uso: python3 _build.py            -> página final + PDF
#      python3 _build.py preview X  -> vista previa en el archivo X
import os,re,sys,subprocess,tempfile
D=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(D,'..','index.html'),encoding='utf-8').read()
PRE=len(sys.argv)>2 and sys.argv[1]=='preview'
PDF='locoviniAUDIO-mezcla-y-masterizacion.pdf'
head=src[:src.find('<style')]; css=src[src.find('<style>')+7:src.find('</style>')]
hdr=src[src.find('<header class="bar">'):src.find('</header>')+9]
logo=re.search(r'<svg viewBox="40 80 1245 1040".*?</svg>',hdr,re.S).group(0)
btn=re.search(r'<button class="theme".*?</button>',hdr,re.S).group(0)
script=src[src.rfind('<script>'):src.rfind('</script>')+9]
T='Información para mezcla y masterización · locoviniAUDIO'
DESC='Cómo enviar tus archivos, cómo trabajo, plazos, pagos y formatos de entrega para mezcla y masterización en locoviniAUDIO.'
head=re.sub(r'(<meta name="description" content=")[^"]*',r'\g<1>'+DESC,head)
head=re.sub(r'(<meta property="og:title" content=")[^"]*',r'\g<1>Información para mezcla y masterización',head)
head=re.sub(r'(<meta property="og:description" content=")[^"]*',r'\g<1>'+DESC,head)
head=re.sub(r'(<meta property="og:url" content=")[^"]*',r'\g<1>https://locoviniaudio.net/mezcla-y-master/',head)
head=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',head)
if PRE: head=head.replace('</title>','</title>\n<meta name="claude:search" content="Vista previa de la página de información para mezcla y masterización de locoviniAUDIO: envío de archivos, proceso, plazos, pagos y formatos. Fondo negro con acentos capuchino y una consola de faders.">')

# ---------- contenido (lo usan la página y el PDF) ----------
MEZCLA=[
 ('Canales individuales en WAV','En la misma calidad en que grabaste (44.1 kHz / 16 bits, 48 kHz / 24 bits o superior). No los conviertas.'),
 ('Sin procesos','Sin ecualización, compresión ni efectos. Si un efecto es parte del sonido, envíame las dos versiones: con y sin él.'),
 ('Todos desde el mismo punto','Exporta cada canal desde el inicio de la canción, aunque empiece en silencio. Así todo cae en su lugar.'),
 ('Tempo y compás','Ponlos en el nombre de la carpeta, junto al nombre del tema.'),
 ('Una mezcla borrador en MP3','Estéreo, como la tengas. Me ayuda a entender la idea que tienes en la cabeza.'),
 ('Dos o más referencias','Enlaces de Spotify, Apple Music o YouTube, de preferencia del mismo género.'),
]
MASTER=[
 ('La mezcla final en WAV estéreo','A 24 bits si tu sesión lo permite, y en su frecuencia original (44.1, 48 kHz o superior).'),
 ('Sin limitador en el máster','Deja unos 3 dB libres antes de 0 dB y revisa que nada sature. Si ya la tienes con limitador, envíala también como guía.'),
 ('Dos o más referencias','Canciones que suenen como quieres que suene la tuya.'),
]
PASOS=[
 ('Conversamos','Nos reunimos, en persona o en línea, con quienes participan en el proyecto. Mientras mejor entienda el sonido que buscas, mejor será el resultado.'),
 ('Reviso tu material','Escucho todo, te aviso si falta algo y acordamos el alcance y el precio.'),
 ('Reservas tu lugar','Con el 50 % de anticipo tu proyecto entra a mi cola de trabajo y te digo cuándo comienzo y qué día te entrego la primera versión.'),
 ('Mezclo','Recibes la primera pre-mezcla en MP3 en un máximo de 3 días hábiles desde que comienzo.'),
 ('Escuchas y comentas','Ponla en los equipos donde siempre oyes música: carro, audífonos, parlante. Hago los cambios y te la reenvío, las veces que haga falta, hasta que la apruebes.'),
 ('Masterizo','Con la mezcla aprobada, recibes el pre-máster en un máximo de 2 días hábiles. También lo ajusto hasta tu aprobación.'),
 ('Entrega final','Cancelas el 50 % restante y recibes los másters finales por un enlace de Dropbox.'),
]
FORM=[
 ('Máster principal','WAV · 24 bits','En la frecuencia de tu sesión','Para Spotify, Apple Music y las demás plataformas.'),
 ('Máster 16 bits','WAV · 16 bits','44.1 kHz','Para distribuidoras que solo aceptan este formato y para CD.'),
 ('Máster para video','WAV · 24 bits','48 kHz','Para el editor de tu videoclip.'),
 ('MP3','MP3 · 320 kbps','48 kHz','Para escuchar y compartir por WhatsApp.'),
]
WA='https://wa.me/593992747368?text='
def li(rows): return ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in rows)
HOME='https://locoviniaudio.net/' if PRE else '/'
IC_WA='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>'
IC_DL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg>'
dl=('<span class="btn" aria-disabled="true">'+IC_DL+'Descargar en PDF</span>') if PRE else f'<a class="btn" href="{PDF}" download>{IC_DL}Descargar en PDF</a>'

CSS2='''
/* página de información */
html{scroll-padding-top:76px}
.hero .wrap.info{grid-template-columns:minmax(0,1fr) minmax(0,1fr);padding-block:60px}
.info h1{font-size:clamp(26px,4vw,44px)!important}
.desk{background:var(--surface);border:1px solid var(--line-strong);border-radius:18px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.22)}
.chn{border-left:1px solid var(--line);padding:20px 8px 18px;display:grid;justify-items:center;gap:14px;text-align:center}
.chn:first-child{border-left:0}
.chn .n{font-family:var(--f-mono);font-weight:500;font-size:clamp(26px,3.4vw,38px);line-height:1}
.chn .u{font-size:13px;line-height:1.3;color:var(--muted);min-height:2.6em}
.chn .l{font-weight:600;font-size:14px}
.trk{position:relative;width:12px;height:170px;border-radius:6px;background:var(--fader)}
.trk i{position:absolute;left:50%;top:var(--y);width:34px;height:58px;margin-left:-17px;border-radius:7px;background:repeating-linear-gradient(180deg,var(--ink) 0 5px,var(--surface) 5px 7px);border:2px solid var(--surface)}
@media (prefers-reduced-motion:no-preference){.trk i{animation:fd 7s ease-in-out infinite alternate}.chn:nth-child(2) .trk i{animation-duration:5.6s;animation-direction:alternate-reverse}.chn:nth-child(3) .trk i{animation-duration:8.4s}@keyframes fd{from{transform:translateY(-9px)}to{transform:translateY(9px)}}}
.idx{display:none;gap:8px;flex-wrap:wrap;margin-top:22px}
@media (max-width:820px){.hero .wrap.info{grid-template-columns:minmax(0,1fr);padding-block:36px}.idx{display:flex}.trk{height:120px}}
.two{display:grid;gap:16px}.two>.panel .need{grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 40px}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:26px 24px}
.panel h3{font-size:20px;font-weight:600;margin-bottom:18px}
.need{list-style:none;margin:0;padding:0;display:grid;gap:16px}
.need li{display:grid;gap:2px;padding-left:22px;position:relative}
.need li::before{content:"";position:absolute;left:0;top:9px;width:8px;height:8px;border-radius:50%;background:var(--latte)}
.need b{font-weight:600}.need span{color:var(--muted);font-size:15px}
.side{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.tree{font-family:var(--f-mono);font-size:13px;line-height:1.9;background:var(--surface-2);border-radius:12px;padding:16px 18px;margin:0}
.tree b{color:var(--latte);font-weight:500;display:block}.tree span{display:block;padding-left:18px;border-left:1px solid var(--line-strong);margin-left:6px}
.panel p{margin:14px 0 0;color:var(--muted);font-size:15px}
@media (max-width:820px){.side,.two>.panel .need{grid-template-columns:minmax(0,1fr)}.panel{padding:22px 18px}}
.fw{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.fw label{display:grid;gap:6px;font-size:14px;font-weight:600}
.fw .w{grid-column:1/-1}
.fw input,.fw select,.fw textarea{width:100%;font:inherit;font-weight:400;font-size:16px;color:var(--fg);background:var(--surface-2);border:1px solid var(--line-strong);border-radius:10px;padding:11px 13px;min-height:46px}
.fw textarea{min-height:88px;resize:vertical}
.fw input::placeholder,.fw textarea::placeholder{color:var(--muted);opacity:.8}
@media (max-width:560px){.fw{grid-template-columns:minmax(0,1fr)}}
.path{list-style:none;margin:0;padding:0;counter-reset:s;position:relative;max-width:none}
.path li{counter-increment:s;display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:4px 18px;padding:0 0 28px;position:relative}
.path li::before{content:counter(s);font-family:var(--f-mono);width:44px;height:44px;border-radius:12px;border:1px solid var(--line-strong);background:var(--surface);display:grid;place-items:center;color:var(--latte);z-index:1;grid-row:1/3}
.path li:not(:last-child)::after{content:"";position:absolute;left:21px;top:44px;bottom:0;width:2px;background:var(--line-strong)}
.path li:last-child{padding-bottom:0}
.path h3{font-size:18px;font-weight:600;align-self:center}
.path p{margin:0;color:var(--muted);grid-column:2/4;max-width:62ch}
.path .d{font-family:var(--f-mono);font-size:13px;color:var(--on-latte);background:var(--latte);border-radius:999px;padding:3px 11px;align-self:center;white-space:nowrap}
@media (max-width:480px){.path li{column-gap:14px}.path .d{grid-column:2;justify-self:start}.path p{grid-column:2}.path li::before{grid-row:1/4}}
.note{color:var(--muted);max-width:66ch;margin:28px 0 0}
.fmts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.fmt{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:20px 18px;display:grid;gap:8px;align-content:start}
.fmt h3{font-weight:600;font-size:17px}.fmt .s{font-family:var(--f-mono);font-size:14px;color:var(--latte);line-height:1.5}
.fmt p{margin:0;color:var(--muted);font-size:15px}
@media (max-width:900px){.fmts{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:480px){.fmts{grid-template-columns:minmax(0,1fr)}}
.pay{display:grid;grid-template-columns:1fr 1fr;border-radius:16px;overflow:hidden;border:1px solid var(--latte)}
.pay div{padding:26px 22px;background:var(--surface)}.pay div:first-child{background:var(--latte);color:var(--on-latte)}
.pay b{font-family:var(--f-mono);font-weight:500;font-size:clamp(34px,6vw,52px);line-height:1;display:block;margin-bottom:12px}
.pay span{font-size:15px;display:block}
.extra{margin-top:16px}
.pvbar{background:var(--latte);color:var(--on-latte);font-size:14px;padding:10px 0}
'''
if PRE: CSS2+='.btn[aria-disabled]{opacity:.65;cursor:default}'

dias={3:'máx. 3 días hábiles',5:'máx. 2 días hábiles',2:'50 % anticipo',6:'50 % saldo'}
pasos=''.join(f'<li><h3>{a}</h3>'+(f'<span class="d">{dias[i]}</span>' if i in dias else '')+f'<p>{b}</p></li>' for i,(a,b) in enumerate(PASOS))
fmts=''.join(f'<article class="fmt"><h3>{a}</h3><div class="s">{b}<br>{c}</div><p>{d}</p></article>' for a,b,c,d in FORM)
chn=''.join(f'<div class="chn"><span class="l">{l}</span><div class="trk" aria-hidden="true"><i style="--y:{y}%"></i></div><span class="n">{n}</span><span class="u">{u}</span></div>' for l,n,u,y in [
 ('Mezcla','3','días hábiles máx. por canción',22),('Máster','2','días hábiles máx. por canción',42),('Cambios','∞','hasta que la apruebes',10),('Anticipo','50%','para reservar tu lugar',33)])
nav=[('#archivos','Qué enviar'),('#proceso','Proceso'),('#entrega','Entrega'),('#pago','Pago')]
page=f'''{head}<style>{css}{CSS2}</style>
</head>
<body>
{'<div class="pvbar"><div class="wrap"><b>Vista previa para revisar.</b> Todavía no está publicada en locoviniaudio.net. El botón del PDF se activa al publicarla.</div></div>' if PRE else ''}
<header class="bar"><div class="wrap">
  <a class="brand" href="{HOME}" aria-label="locoviniAUDIO, inicio">{logo}<span>LOCOVINIAUDIO</span></a>
  <nav class="links" aria-label="Secciones">{''.join(f'<a href="{h}">{t}</a>' for h,t in nav)}<a class="cta" href="#ficha">Enviar mi tema</a></nav>
  {btn}
</div></header>
<main>
<section class="hero"><div class="wrap info">
  <div>
    <p class="eyebrow">Información para clientes</p>
    <h1>Mezcla y masterización <em>de principio a fin</em></h1>
    <p class="lede">Aquí está todo lo que necesitas saber para trabajar tu música conmigo: qué archivos enviarme, cómo es el proceso, cuánto demora, cómo se paga y qué recibes al final.</p>
    <div class="actions"><a class="btn pri" href="#archivos">Qué debo enviar</a>{dl}</div>
    <div class="idx">{''.join(f'<a class="chip" href="{h}">{t}</a>' for h,t in nav[1:])}</div>
  </div>
  <div class="desk">{chn}</div>
</div></section>

<section class="sec" id="archivos"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Recepción de archivos</span><h2>Qué debes enviarme</h2></div>
  <p>Con el material completo y ordenado empiezo antes, y todo el tiempo se va en que tu canción suene bien.</p></div>
  <div class="two">
    <div class="panel"><h3>Para mezcla</h3><ul class="need">{li(MEZCLA)}</ul></div>
    <div class="side">
      <div class="panel"><h3>Así se ve una carpeta lista</h3>
        <div class="tree"><b>Mi Canción - 120 BPM - 4x4</b><span>01 Bombo.wav</span><span>02 Caja.wav</span><span>03 Bajo.wav</span><span>04 Guitarra L.wav</span><span>05 Guitarra R.wav</span><span>06 Voz principal.wav</span><span>Mezcla borrador.mp3</span></div>
        <p>Súbela a Drive, Dropbox o WeTransfer y envíame el enlace.</p></div>
      <div class="panel"><h3>Solo para masterización</h3><ul class="need">{li(MASTER)}</ul></div>
    </div>
  </div>
</div></section>

<section class="sec" id="ficha"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Ficha del tema</span><h2>Envíame tu proyecto por WhatsApp</h2></div>
  <p>Llena lo que tengas y el mensaje se arma solo, listo para enviar. También puedes escribirme a locovini@hotmail.com.</p></div>
  <form class="panel fw" id="f">
    <label>Artista o banda<input id="f-artista" autocomplete="off"></label>
    <label>Nombre del tema<input id="f-tema" autocomplete="off"></label>
    <label>Qué necesitas<select id="f-servicio"><option>Mezcla y masterización</option><option>Solo mezcla</option><option>Solo masterización</option></select></label>
    <label>Tempo y compás<input id="f-tempo" placeholder="120 BPM, 4/4" autocomplete="off"></label>
    <label class="w">Enlace de los archivos<input id="f-enlace" inputmode="url" placeholder="Drive, Dropbox o WeTransfer" autocomplete="off"></label>
    <label class="w">Canciones de referencia<textarea id="f-refs" placeholder="Pega dos o más enlaces"></textarea></label>
    <label class="w">Qué sonido buscas<textarea id="f-idea" placeholder="Cuéntame con tus palabras cómo la imaginas"></textarea></label>
    <div class="w"><a class="btn pri" id="f-wa" href="{WA}" target="_blank" rel="noopener">{IC_WA}Abrir WhatsApp con mi ficha</a></div>
  </form>
</div></section>

<section class="sec" id="proceso"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Forma de trabajo y plazos</span><h2>Así trabajamos tu canción</h2></div>
  <p>Los plazos son por canción y en días hábiles: no cuentan los fines de semana ni los días en que tengo un evento en vivo. Corren desde que comienzo cada etapa, no desde que recibo los archivos.</p></div>
  <ol class="path">{pasos}</ol>
  <p class="note">En un EP o un disco los plazos se cuentan canción por canción, y acordamos juntos el calendario antes de empezar.</p>
</div></section>

<section class="sec" id="entrega"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Formatos de entrega</span><h2>Qué recibes al final</h2></div>
  <p>Cada archivo tiene su uso. Los recibes todos juntos por un enlace de descarga de Dropbox.</p></div>
  <div class="fmts">{fmts}</div>
</div></section>

<section class="sec" id="pago"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Forma de pago</span><h2>Mitad al inicio, mitad al final</h2></div>
  <p>Puedes pagar con transferencia o depósito. <a href="https://locoviniaudio.net/pagos/">Aquí están mis cuentas</a>.</p></div>
  <div class="pay"><div><b>50%</b><span>Anticipo. Al confirmarlo, tu proyecto entra a la cola de trabajo.</span></div><div><b>50%</b><span>Saldo. Se cancela contra la entrega de los másters finales.</span></div></div>
  <div class="panel extra"><h3>Qué tiene un costo adicional</h3><ul class="need">
    <li><b>Mezclas adicionales</b><span>Stems, pista instrumental u otras versiones del tema. Pídelas al inicio y las incluimos en el precio.</span></li>
    <li><b>Cambios después de aprobar</b><span>Los cambios son ilimitados mientras trabajamos cada etapa. Si ya aprobaste la mezcla o el máster, o ya recibiste los archivos finales, un cambio nuevo se cobra aparte.</span></li></ul></div>
</div></section>

<section class="sec" style="border-bottom:0"><div class="wrap contact">
  <div><span class="kicker">Contacto</span><h2>¿Te quedó alguna duda?</h2><p>Escríbeme antes de enviar los archivos y lo resolvemos.</p></div>
  <div class="cards"><a class="ccard wa" href="{WA}Hola%20Fernando%2C%20tengo%20una%20duda%20sobre%20mezcla%20y%20masterizaci%C3%B3n" target="_blank" rel="noopener"><span class="ic">{IC_WA}</span><span><b>WhatsApp</b><small>+593 99 274 7368</small></span><span class="go">→</span></a>
  <a class="ccard" href="{HOME}#trabajos"><span class="ic">{IC_DL.replace('M12 4v11M7 11l5 5 5-5M5 20h14','M8 5l11 7-11 7z')}</span><span><b>Escucha mis trabajos</b><small>Mezclas y masterizaciones</small></span><span class="go">→</span></a></div>
</div></section>
</main>
<footer><div class="wrap"><span class="quote">Pasión, innovación y compromiso en cada proyecto</span><span>© 2026 locoviniAUDIO · Fernando Lituma López</span></div></footer>
{script}
<script>
(function(){{
var ids=['artista','tema','servicio','tempo','enlace','refs','idea'],K='lva-ficha';
var nom={{artista:'Artista',tema:'Tema',servicio:'Servicio',tempo:'Tempo y compás',enlace:'Archivos',refs:'Referencias',idea:'Sonido que busco'}};
function el(i){{return document.getElementById('f-'+i)}}
try{{var g=JSON.parse(localStorage.getItem(K)||'{{}}');ids.forEach(function(i){{if(g[i])el(i).value=g[i]}})}}catch(e){{}}
function arma(){{var t='Hola Fernando, te envío mi proyecto:',o={{}};
ids.forEach(function(i){{var v=el(i).value.trim();o[i]=v;if(v)t+='\\n*'+nom[i]+':* '+v}});
el('wa').href='{WA}'+encodeURIComponent(t);try{{localStorage.setItem(K,JSON.stringify(o))}}catch(e){{}}}}
document.getElementById('f').addEventListener('input',arma);
document.getElementById('f').addEventListener('submit',function(e){{e.preventDefault()}});arma();
}})();
</script>
</body>
</html>
'''
if PRE:
    open(sys.argv[2],'w',encoding='utf-8').write(page); sys.exit()
open(os.path.join(D,'index.html'),'w',encoding='utf-8').write(page)

# ---------- PDF ----------
pcss='''@page{size:A4;margin:0}*{box-sizing:border-box}
:root{--ink:#1a1a1a;--fader:#9a8064}
body{margin:0;font:10.6pt/1.45 "Instrument Sans",sans-serif;color:#1a1a1a;-webkit-print-color-adjust:exact}
.pg{width:210mm;height:297mm;padding:15mm 16mm 12mm;background:#f7f3ee;position:relative;break-after:page;overflow:hidden}.pg:last-child{break-after:auto}
.top{display:flex;align-items:center;gap:10px;font:9pt Michroma;letter-spacing:.14em}.top svg{width:44px}.top a{margin-left:auto;font:10pt "Instrument Sans";letter-spacing:0;color:#7d5a37}
h1{font:400 20pt/1.2 Michroma;margin:9mm 0 6mm}h2{font:400 12.5pt Michroma;margin:7.5mm 0 3.5mm;color:#7d5a37}
.n{display:grid;grid-template-columns:repeat(4,1fr);background:#1a1612;color:#f2f0ed;border-radius:10px}.n div{padding:12px 14px;border-left:1px solid #45423d}.n div:first-child{border:0}.n b{font:500 22pt/1.1 "IBM Plex Mono";color:#c8a27c;display:block}
ul,ol{margin:0;padding:0;list-style:none}.g{display:grid;grid-template-columns:1fr 1fr;gap:3.2mm 9mm}li b{display:block;font-weight:600}li span{color:#4d4842}
ol{counter-reset:s;display:grid;gap:1.4mm}ol li{counter-increment:s;padding-left:10mm;position:relative}ol li::before{content:counter(s);position:absolute;left:0;top:1px;font:500 13pt/1 "IBM Plex Mono";color:#a67c52}
table{width:100%;border-collapse:collapse}td{padding:1.5mm 3mm 1.5mm 0;border-top:1px solid #cbbfae;vertical-align:top}td:first-child{font-weight:600;white-space:nowrap}td.m{font-family:"IBM Plex Mono";font-size:9.6pt;white-space:nowrap}
.f{position:absolute;left:16mm;right:16mm;bottom:9mm;display:flex;justify-content:space-between;font-size:9.5pt;color:#625d56}p{margin:0 0 2mm}a{color:#7d5a37}'''
top=f'<div class="top">{logo}<span>LOCOVINIAUDIO</span><a href="https://locoviniaudio.net/mezcla-y-master/">locoviniaudio.net/mezcla-y-master</a></div>'
foot=lambda n:f'<div class="f"><span>Fernando Lituma · WhatsApp +593 99 274 7368 · locovini@hotmail.com</span><span>{n} de 2</span></div>'
pdfh=f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>{T}</title><style>{pcss}</style><body>
<div class="pg">{top}<h1>Información para mezcla y masterización</h1>
<div class="n"><div><b>3</b>días hábiles máximo por canción, mezcla</div><div><b>2</b>días hábiles máximo por canción, máster</div><div><b>∞</b>cambios hasta que la apruebes</div><div><b>50%</b>de anticipo para reservar</div></div>
<h2>Qué enviar para mezcla</h2><ul class="g">{li(MEZCLA)}</ul>
<h2>Qué enviar solo para masterización</h2><ul class="g">{li(MASTER)}</ul>
<h2>Cómo enviarlo</h2><p>Todo dentro de una carpeta con el nombre del tema, el tempo y el compás. Por ejemplo: <b>Mi Canción - 120 BPM - 4x4</b>. Súbela a Drive, Dropbox o WeTransfer y envíame el enlace por WhatsApp o correo.</p>{foot(1)}</div>
<div class="pg">{top}<h2 style="margin-top:5mm">Forma de trabajo y plazos</h2><ol>{li(PASOS)}</ol>
<p style="margin-top:4mm">Los plazos son por canción y en días hábiles: no cuentan los fines de semana ni los días en que tengo un evento en vivo. Corren desde que comienzo cada etapa, no desde que recibo los archivos. En un EP o un disco se cuentan canción por canción, y acordamos juntos el calendario.</p>
<h2>Qué recibes al final</h2><table>{''.join(f'<tr><td>{a}</td><td class="m">{b}<br>{c}</td><td>{d}</td></tr>' for a,b,c,d in FORM)}</table>
<h2>Pago y costos adicionales</h2><p><b>50 % de anticipo</b> para entrar a la cola de trabajo y <b>50 % contra la entrega</b> de los másters finales. Mis cuentas están en <a href="https://locoviniaudio.net/pagos/">locoviniaudio.net/pagos</a>.</p>
<p>Tienen costo adicional las mezclas extra (stems, pista instrumental u otras versiones) y los cambios pedidos después de aprobar la mezcla o el máster, o de recibir los archivos finales.</p>{foot(2)}</div></body></html>'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None); g=b.new_page(); g.set_content(pdfh); g.wait_for_timeout(400)
    g.pdf(path=os.path.join(D,PDF),prefer_css_page_size=True,print_background=True); b.close()
