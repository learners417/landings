# -*- coding: utf-8 -*-
"""Landings cortas de agenda (12 dic 2026, pedido de TCD): /enero-cobrado y /programa-de-tu-centro.

Arriba: el título exacto de la página, el video y un botón. El video ya cuenta casi todo;
la página solo completa lo que el video no dice: para quién es, qué te llevas, quién es Javo
(foto real), pruebas reales y las dudas que frenan.

El botón abre un formulario por pasos (una pregunta por pantalla). Lo PRIMERO son nombre,
correo y WhatsApp: se guardan en GHL apenas los escribe, aunque después no agende. Luego
4 preguntas de calificación y, al final, el calendario de GHL con sus datos ya puestos.
Quien no califica no ve el calendario: se lo lleva con tono amable a Colección Libres.

Movimiento SOLO con datos reales: si existe y está al día, site/movimiento-<ruta>.json con reservas
reales de la semana (solo nombre y ciudad de quien dio permiso). Si no hay dato real, no se muestra nada.
Sin fechas de llamadas en la página (TCD, 12 dic): solo el regalo; el calendario de GHL muestra los días.

Arma fijas/<ruta>.html y la copia a site/<ruta>.html.  Uso: python3 landing_corta.py
"""
import json, pathlib, html

ECO = pathlib.Path(__file__).parent
CDN = 'https://cdn.jsdelivr.net/gh/learners417/landings@main/'
PIXEL = '1306012398373458'

# ── Donde se guarda cada paso del formulario ──────────────────────────────────────────────
# URL del disparador «Inbound Webhook» del flujo de GHL «Agenda · datos del formulario».
# Vacía = el formulario anda igual (y el calendario recibe los datos), pero no guarda nada antes de agendar.
CAPTURA_URL = 'https://services.leadconnectorhq.com/hooks/SImzaMApYvtVV8UzvlgD/webhook-trigger/c9b13dcf-2447-4964-9460-8ef3438b7acd'

# ── El video de cada página ──────────────────────────────────────────────────────────────
# Uno de: {'wistia': 'id'} · {'youtube': 'id'} · {'mp4': 'url', 'tapa': 'url'} · {} (lugar reservado).
VIDEO_PROF = {}
VIDEO_CENTROS = {}

# Portada del video (TCD, 12 dic 18:25): sin título encima, como /instala-tu-clinica: una toma real de Javo en el sur
# y la píldora «Toca para verlo». Cada página con su foto.

# Cinta de la Colección Libres en la pantalla de quien no califica. Sin número nunca.
# activa=False hasta que TCD diga si se menciona la promo y hasta cuándo. Vista previa: ?promo=1
PROMO = dict(activa=False, desde='2026-12-18', hasta='2027-01-07', texto='Precio de fiestas')

CASOS = [  # (video, nombre, miniatura) · los mismos testimonios reales que ya estaban en la página
 ('6abc83aa6c64b8e488a2f025.mp4', 'Ani', '6abc83aa6c64b8e488a2f025-ani.webp'),
 ('6aa0b1e2fb76acb4a93c0ffd.mp4', 'Rosana', '6aa0b1e2fb76acb4a93c0ffd.webp'),
 ('6ab9b6e65597aeb9d7eca5b7.mp4', 'Gastón', '6ab9b6e65597aeb9d7eca5b7.webp'),
 ('6ab9e5fa5597aeb9d7f13c31.mp4', 'Majo', '6ab9e5fa5597aeb9d7f13c31.webp'),
 ('6aa0b40116ed327815b69e1a.mp4', 'Kath', '6aa0b40116ed327815b69e1a.webp'),
 ('6ab9e2aac13d4373c2d28d8a.mp4', 'Damián', '6ab9e2aac13d4373c2d28d8a.webp'),
 ('6ab9ba4abe703c7b30305435.mp4', 'Karina', '6ab9ba4abe703c7b30305435.webp'),
 ('6ab9e143b4d207ff9d0c5bc7.mp4', 'Federico', '6ab9e143b4d207ff9d0c5bc7.webp'),
 ('6abaf9a37ef452865a2fd7b4.mp4', 'Alejandra', '6abaf9a37ef452865a2fd7b4-ale.webp'),
 ('6ab9df5c5597aeb9d7f0b331.mp4', 'Grace', '6ab9df5c5597aeb9d7f0b331.webp'),
 ('6ad260a5f9a985d42cbe18a8.mp4', 'Roberto', '6ad260a5f9a985d42cbe18a8.webp'),
 ('6aa0b1e24f7a82c2a89ab5c7.mov', '', '6aa0b1e24f7a82c2a89ab5c7.webp'),
]
MEDIA = 'https://assets.cdn.filesafe.space/SImzaMApYvtVV8UzvlgD/media/'

PAGINAS = {
 'enero-cobrado': dict(
  vertical='profesionales', cupos='Solo 7 lugares', cal='xOi4KZWqWXpIxv6EQCtd', minutos=30,
  titulo='Que tu consulta cobre sin depender de tus horas',
  desc='Para profesionales con la agenda llena que llegaron al techo de sus horas. Llamada de 30 minutos, sin costo.',
  eyebrow='Para profesionales con la agenda llena',
  h1='Te armo el sistema para que tu consulta <em>cobre sin depender de tus horas.</em>',
  boton='Quiero mi regalo',
  foto=CDN + 'imgs/centros/v3/retrato.webp', foto_pos='50% 18%', tapa=CDN + 'imgs/centros/v3/tapa-prof.webp', tapa_pos='50% 50%', duracion='4:40',
  regalo_t='Lo que te llevas de la llamada',
  regalo=[('Tu primer programa, armado', 'Lo que incluye, cuántas semanas dura y cómo se cobra. Lo preparo yo antes de vernos.'),
          ('El mensaje para ofrecerlo, escrito', 'Para los consultantes que ya confían en ti. Sin anuncios ni desconocidos.')],
  regalo_pie='Es tuyo, sigamos trabajando juntos o no.',
  si=['Atiendes hace 5 años o más.', 'Tienes consultantes todas las semanas.', 'Llegaste al techo de tus horas: si paras, se para todo.'],
  no=['Recién empiezas.', 'Buscas tus primeros consultantes.'],
  no_pie='Para ese momento armé mi Colección Libres: la app, los libros, los juegos y la comunidad. Te va a servir más que una llamada.',
  cita=('Nadie me pide rebaja. Antes me pedían todo el tiempo.', 'Ani', 'Ani Martínez', 'Trabajó conmigo'),
  cita2=('23 años atendiendo y este año por primera vez dejé de sentir que mi trabajo me estaba comiendo viva.', 'Rosana', 'Rosana', 'Trabajó conmigo'),
  pasos=['Dejas tus datos y respondes 4 preguntas. Toma 1 minuto.', 'Eliges tu horario.', 'Preparo tu regalo con lo que me contaste.',
         'Nos vemos 30 minutos por videollamada y te lo entrego.'],
  faq=[('¿Me vas a vender algo?', 'Al final te cuento en qué más puedo ayudarte. Si no te interesa, me dices que no y te llevas tu programa igual.'),
       ('¿Y si a mis consultantes les molesta?', 'Escribimos solo a quienes ya tienen vínculo contigo, uno por uno y con tu criterio profesional. Si prefieres, te lo llevas escrito y lo envías cuando quieras.'),
       ('¿Mi especialidad sirve para esto?', 'Lo armo con lo que me cuentas: qué haces, cómo cobras hoy y a quién se lo ofrecerías.'),
       ('¿Y si no me gusta vender?', 'El mensaje suena a ti: es una invitación a alguien que ya confía en tu trabajo.'),
       ('¿Cuánto cuesta?', 'La llamada es sin costo. Lo que viene después depende de tu caso y te lo digo en la llamada, antes de cualquier pago.')],
  preguntas=[
   ('anios', '¿Hace cuántos años atiendes?', ['Menos de 2', 'De 2 a 5', 'De 5 a 10', 'Más de 10']),
   ('consultantes', '¿Cuántos consultantes atiendes por semana?', ['Menos de 5', 'De 5 a 15', 'De 15 a 30', 'Más de 30']),
   ('facturacion', '¿Cuánto factura tu consulta por mes, más o menos?', ['Menos de 1.000 USD', 'De 1.000 a 3.000 USD', 'De 3.000 a 6.000 USD', 'Más de 6.000 USD', 'Prefiero no decirlo']),
   ('resolver', '¿Qué te gustaría resolver primero?', ['Dejar de depender de mis horas', 'Ordenar cómo cobro', 'Que mis consultantes sigan conmigo', 'Otra cosa']),
  ],
  # No califica (etapa 1, avatar nivel alto del 11 dic): menos de 2 años, menos de 5 consultantes por semana o menos de 1.000 USD al mes.
  no_califica='a.anios==="Menos de 2"||a.consultantes==="Menos de 5"||a.facturacion==="Menos de 1.000 USD"',
  no_t='Para tu momento, mi Colección Libres te va a servir más.', no_fin='Cuando tu consulta crezca, esta llamada te va a estar esperando.',
  no_p='Por lo que me cuentas, hoy te conviene empezar por aquí antes que por una llamada. Es lo mismo que le recomendaría a un colega.',
 ),
 'programa-de-tu-centro': dict(
  vertical='centros', cupos='Solo 3 centros', cal='tkpCZBdxgaSeP5Y4oJPr', minutos=20,
  titulo='Un ingreso mensual para tu centro que no depende del turno de cada día',
  desc='Para centros de salud y bienestar integral con 5 profesionales o más. Llamada de 20 minutos, sin costo.',
  eyebrow='Para centros de salud y bienestar integral con 5 profesionales o más',
  h1='Le armo a tu centro un ingreso mensual <em>que no depende del turno de cada día.</em>',
  boton='Quiero el regalo para mi centro',
  foto=CDN + 'imgs/centros/v3/javo-nieve-m.webp', foto_pos='50% 25%', tapa=CDN + 'imgs/centros/v3/tapa-centros.webp', tapa_pos='50% 50%', duracion='4:10',
  regalo_t='Lo que se lleva tu centro de la llamada',
  regalo=[('La suscripción mensual de tu centro, armada', 'Un grupo online que da uno de tus especialistas y el centro cobra cada mes. Lo preparo yo antes de vernos.'),
          ('El mensaje para quienes ya se atienden', 'Para quienes esperan turno o ya terminaron su plan. Sin anuncios ni desconocidos.')],
  regalo_pie='Es del centro, sigamos trabajando juntos o no.',
  si=['Tu centro tiene 5 profesionales o más.', 'Los gastos llegan fijos y el ingreso, turno por turno.', 'Todo termina pasando por ti.'],
  no=['Trabajas solo.', 'Tu centro recién arranca.'],
  no_pie='Si decide un socio, súmalo a la llamada.',
  cita=('23 años atendiendo y este año por primera vez dejé de sentir que mi trabajo me estaba comiendo viva.', 'Rosana', 'Rosana', 'Trabajó conmigo'),
  cita2=('Nadie me pide rebaja. Antes me pedían todo el tiempo.', 'Ani', 'Ani Martínez', 'Trabajó conmigo'),
  pasos=['Dejas tus datos y respondes 4 preguntas. Toma 1 minuto.', 'Eliges tu horario.', 'Preparo la suscripción de tu centro con lo que me contaste.',
         'Nos vemos 20 minutos por videollamada y te la entrego.'],
  faq=[('¿Qué tiene que hacer mi equipo?', 'Poner una hora por semana de un profesional. El programa, la página con el cobro y los mensajes los armo yo.'),
       ('¿Reemplaza la atención individual?', 'No. Acompaña a quien espera turno o a quien ya terminó su plan. No promete resultados clínicos.'),
       ('¿Hay que prepararlo con tiempo?', 'No. Lo dejo listo en privado. Lo revisan tranquilos y lo lanzan cuando quieran.'),
       ('¿Me vas a vender algo?', 'Al final te cuento en qué más puedo ayudarte. Si no les interesa, se llevan lo armado igual.'),
       ('¿Cuánto cuesta?', 'La llamada es sin costo. El valor de lo que sigue depende del tamaño del centro y te lo digo en la llamada, con sus números.')],
  preguntas=[
   ('profesionales', '¿Cuántos profesionales atienden en tu centro?', ['De 1 a 4', 'De 5 a 10', 'De 11 a 20', 'Más de 20']),
   ('facturacion', '¿Cuánto factura el centro por mes, más o menos?', ['Menos de 5.000 USD', 'De 5.000 a 15.000 USD', 'De 15.000 a 40.000 USD', 'Más de 40.000 USD', 'Prefiero no decirlo']),
   ('decide', '¿Quién decide en el centro?', ['Yo, soy dueño o dueña', 'Lo decido con un socio', 'Decide otra persona']),
   ('especialidad', '¿Qué especialidad tiene el centro?', ['Salud mental', 'Rehabilitación y kinesiología', 'Nutrición', 'Medicina integrativa', 'Terapias y bienestar', 'Otra']),
  ],
  no_califica='a.profesionales==="De 1 a 4"',
  no_t='Para un equipo de tu tamaño, mi Colección Libres te va a servir más.', no_fin='Cuando el centro crezca, esta llamada te va a estar esperando.',
  no_p='Esta llamada es para centros de 5 profesionales o más. Para tu momento te conviene empezar por aquí. Es lo mismo que le recomendaría a un colega.',
 ),
}

E = html.escape


def video_html(v, o):
    """El video arriba (TCD, 12 dic 18:38: «llévala al siguiente nivel»).
    Con video cargado: arranca SOLO y sin sonido apenas termina de cargar la página (lo que más reproducciones da en VSL,
    ver el split test de Vidalytics), con el aviso «Tu video ya empezó · Toca para escucharlo». Al tocar, vuelve al
    segundo 0 con sonido. Sin video: la portada con la toma real y el botón de play. La foto es lo primero que pinta."""
    attr = ''
    if v.get('wistia'): attr = ' data-wistia="%s"' % v['wistia']
    elif v.get('youtube'): attr = ' data-yt="%s"' % v['youtube']
    elif v.get('mp4'): attr = ' data-mp4="%s"' % v['mp4']
    else: attr = ' data-falta="1"'
    return ('<div class="vid"%s><div class="pista" aria-hidden="true"></div>'
            '<button type="button" class="tapa" aria-label="Ver el video con sonido, %s minutos">'
            '<img class="poster" src="%s" alt="Javo Katz en el sur" width="960" height="540" fetchpriority="high" style="object-position:%s">'
            '<span class="tapa-tag">Mira esto antes de reservar</span>'
            '<span class="firma"><b>Javo Katz</b><small>Mentor de negocios digitales</small></span>'
            '<span class="play"><i></i></span>'
            '<span class="toca"><b>Toca para verlo</b><small>%s min</small></span>'
            '<span class="mudo-aviso"><span class="parlante"><svg viewBox="0 0 24 24"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M16.5 9.5l4 5M20.5 9.5l-4 5"/></svg></span>'
            '<b>Tu video ya empezó</b><small>Toca para escucharlo <em><s></s><s></s><s></s><s></s></em></small></span>'
            '</button><i class="avance" aria-hidden="true"><i></i></i></div>'
            ) % (attr, o['duracion'], o['tapa'], o['tapa_pos'], o['duracion'])


def pregunta_html(i, n, clave, texto, ops):
    lab = ''.join('<label class="op"><input type="radio" name="%s" value="%s"><span>%s</span></label>' % (clave, E(o), E(o)) for o in ops)
    return ('<fieldset class="qz-p" data-p="%d"><p class="qz-n">Paso %d de %d</p><div class="dice"><img class="av" src="{{FOTO}}" alt="" width="40" height="40">'
            '<p class="qz-q">%s</p></div><div class="ops">%s</div></fieldset>') % (i, i + 1, n, E(texto), lab)


def arma(ruta, o):
    video = VIDEO_PROF if o['vertical'] == 'profesionales' else VIDEO_CENTROS
    n = len(o['preguntas']) + 1
    pasos_q = ''.join(pregunta_html(i + 1, n, *p) for i, p in enumerate(o['preguntas']))
    casos = ''.join('<button type="button" class="t" data-src="%s%s" data-nombre="%s"%s><img loading="lazy" src="%simgs/casos/%s" alt="">%s</button>'
                    % (MEDIA, v, E(nom or 'Testimonio'), '' if k < 4 else ' hidden', CDN, img, '<b>%s</b>' % E(nom) if nom else '')
                    for k, (v, nom, img) in enumerate(CASOS))
    cita = lambda c, cls: ('<figure class="cita %s"><blockquote>%s</blockquote><figcaption><button type="button" class="ver" data-ver="%s">'
                           '<span class="ver-p"></span>Ver el video de %s</button><small>%s</small></figcaption></figure>') % (cls, E(c[0]), c[1], E(c[2]), c[3])
    cfg = dict(ruta=ruta, vertical=o['vertical'], cal=o['cal'], pixel=PIXEL, captura=CAPTURA_URL, minutos=o['minutos'], promo=PROMO)
    out = PLANTILLA
    rep = {
     '{{TITULO}}': E(o['titulo']), '{{DESC}}': E(o['desc']), '{{RUTA}}': ruta,
     '{{EYEBROW}}': E(o['eyebrow']), '{{H1}}': o['h1'], '{{BOTON}}': E(o['boton']),
     '{{VIDEO}}': video_html(video, o), '{{FOTO}}': o['foto'], '{{FOTO_POS}}': o['foto_pos'], '{{CDN}}': CDN,
     '{{REGALO_T}}': E(o['regalo_t']),
     '{{REGALO}}': ''.join('<li><span class="n">%d</span><div><b>%s</b><p>%s</p></div></li>' % (i + 1, E(a), E(b)) for i, (a, b) in enumerate(o['regalo'])),
     '{{REGALO_PIE}}': E(o['regalo_pie']),
     '{{SI}}': ''.join('<li>%s</li>' % E(x) for x in o['si']), '{{NO}}': ''.join('<li>%s</li>' % E(x) for x in o['no']), '{{NO_PIE}}': E(o['no_pie']),
     '{{CITA}}': cita(o['cita'], 'c1'), '{{CITA2}}': cita(o['cita2'], 'c2'), '{{CASOS}}': casos,
     '{{PASOS}}': ''.join('<li><span>%d</span>%s</li>' % (i + 1, E(p)) for i, p in enumerate(o['pasos'])),
     '{{FAQ}}': ''.join('<details><summary>%s</summary><p>%s</p></details>' % (E(q), E(a)) for q, a in o['faq']),
     '{{QZ_N}}': str(n), '{{QZ_PREGUNTAS}}': pasos_q, '{{MIN}}': str(o['minutos']), '{{CUPOS}}': E(o['cupos']),
     '{{CFG}}': json.dumps(cfg, ensure_ascii=False), '{{NO_CALIFICA}}': o['no_califica'],
     '{{NO_T}}': E(o['no_t']), '{{TAPA}}': o['tapa'], '{{NO_P}}': E(o['no_p']), '{{NO_FIN}}': E(o['no_fin'])
    }
    for k, v in rep.items():
        out = out.replace(k, v)
    out = out.replace('{{FOTO}}', o['foto'])   # también la usan las preguntas
    assert '{{' not in out, out[out.find('{{'):out.find('{{') + 40]
    for d in ('fijas', 'site'):
        (ECO / d / (ruta + '.html')).write_text(out, encoding='utf-8')
    return out


PLANTILLA = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{{TITULO}} · Tu Clínica Digital</title>
<meta name="description" content="{{DESC}}">
<meta name="theme-color" content="#1C3345">
<meta property="og:type" content="website">
<meta property="og:title" content="{{TITULO}} · Tu Clínica Digital">
<meta property="og:description" content="{{DESC}}">
<meta property="og:image" content="https://assets.cdn.filesafe.space/SImzaMApYvtVV8UzvlgD/media/69da9fb1b30bc52371f82e69.jpeg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://api.leadconnectorhq.com"><link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="preload" as="image" href="{{TAPA}}" fetchpriority="high">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Literata:ital,opsz,wght@1,7..72,500;1,7..72,600&display=swap" media="print" onload="this.media='all'">
<script>
/* Clarity: la etiqueta del anuncio y los eventos de la página (igual que antes). */
(function(w){w.clarity=w.clarity||function(){(w.clarity.q=w.clarity.q||[]).push(arguments)};
  var k={anuncio:'utm_content',campana:'utm_campaign',conjunto:'utm_term',fuente:'utm_source'},q=new URLSearchParams(location.search),g={};
  try{g=JSON.parse(sessionStorage.getItem('tcd_anuncio')||'{}')||{};}catch(e){g={};}
  Object.keys(k).forEach(function(t){var v=q.get(k[t]);if(v)g[t]=String(v).slice(0,100);});
  try{sessionStorage.setItem('tcd_anuncio',JSON.stringify(g));}catch(e){}
  Object.keys(g).forEach(function(t){try{w.clarity('set',t,g[t]);}catch(e){}});
  w.tcdCl=function(ev){try{w.clarity('event',ev);}catch(e){}};
})(window);
</script>
<!-- ═══ PIXEL DE META ═══ -->
<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('set','autoConfig',false,'1306012398373458');
fbq('init','1306012398373458');
fbq('trackSingle','1306012398373458','PageView');
fbq('trackSingle','1306012398373458','ViewContent',{content_name:'agenda-{{RUTA}}'});
fbq('trackSingleCustom','1306012398373458','VioAgenda',{pagina:'{{RUTA}}'});
</script>
<style>
:root{--lago:#2B4E68;--noche:#1C3345;--crema:#F4EEE3;--papel:#FBF8F1;--oro:#E7C583;--tinta:#1C2A35;--gris:#4A5A66;--linea:#E3DACB}
*{box-sizing:border-box;margin:0;padding:0}
[hidden]{display:none!important}
html{background:#122434!important;-webkit-text-size-adjust:100%;scroll-behavior:smooth;-webkit-tap-highlight-color:transparent}
h1,h2,.qz-q,.qz-t{text-wrap:balance}
:focus-visible{outline:3px solid var(--oro);outline-offset:3px}
body{font:500 17px/1.5 Manrope,system-ui,sans-serif;color:var(--tinta);background:var(--papel);-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
button{font:inherit;cursor:pointer}
em{font-family:Literata,Georgia,serif;font-style:italic;font-weight:500;color:var(--oro)}
.w{max-width:560px;margin:0 auto;padding:0 22px}
h2{font:800 clamp(24px,6.6vw,32px)/1.15 Manrope,sans-serif;text-align:center;letter-spacing:-.01em;color:var(--noche)}
h2 em{color:var(--lago)}
section{padding:52px 0}
.btn{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;max-width:420px;margin:0 auto;min-height:58px;padding:14px 22px;border:0;border-radius:99px;
  background:var(--oro);color:var(--noche);font:800 17.5px/1.2 Manrope,sans-serif;text-decoration:none;box-shadow:0 14px 30px -14px #0008;transition:transform .2s}
.btn:active{transform:scale(.97)}
.btn svg{width:20px;height:20px}
/* ── arriba ── */
.lomo{display:flex;height:6px}.lomo i{flex:1}
.hero{background:radial-gradient(120% 70% at 50% 0,#21496B,var(--noche) 70%);color:var(--papel);padding:16px 0 30px;position:relative;overflow:hidden;text-align:center}
.hero:before{content:"";position:absolute;inset:0;opacity:.06;pointer-events:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)'/%3E%3C/svg%3E")}
.hero .w{position:relative}
.marca{display:inline-flex;align-items:center;gap:8px;font:800 12.5px Manrope,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--oro)}
.marca img{width:20px;height:20px}
h1{font:800 clamp(29px,8vw,44px)/1.08 Manrope,sans-serif;letter-spacing:-.035em;max-width:17em;margin:12px auto 10px;animation:sube .9s cubic-bezier(.2,.8,.2,1) both}
h1 em{display:block;font-family:Literata,Georgia,serif;letter-spacing:-.02em;margin-top:2px}
.bajada{font:600 15.5px/1.45 Manrope,sans-serif;color:#CBD8E0;max-width:34ch;margin:0 auto;animation:sube .9s .1s cubic-bezier(.2,.8,.2,1) both}
@keyframes sube{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.vid{position:relative;z-index:2;aspect-ratio:16/9;overflow:hidden;background:#0d1c27}
.vid iframe,.vid video{position:absolute;inset:0;width:100%;height:100%;border:0}
.tapa{position:absolute;inset:0;display:block;width:100%;border:0;padding:0;background:none;color:inherit}
.tapa img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:vivo 18s ease-in-out infinite alternate}
@keyframes vivo{from{transform:scale(1)}to{transform:scale(1.07)}}
.tapa:after{content:"";position:absolute;inset:50% 0 0;background:linear-gradient(transparent,rgba(16,29,40,.65))}
.tapa-tag{position:absolute;z-index:2;left:12px;top:12px;background:#D7342C;color:#fff;font:800 10.5px/1 Manrope,sans-serif;letter-spacing:.07em;text-transform:uppercase;padding:6px 8px 5px;border-radius:4px;box-shadow:0 6px 14px -6px #000a}
.toca{position:absolute;z-index:2;left:50%;bottom:16px;transform:translateX(-50%);display:flex;align-items:center;gap:10px;white-space:nowrap;padding:6px 16px 6px 6px;border-radius:99px;background:rgba(18,34,47,.62);border:1px solid rgba(231,197,131,.55);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:0 12px 30px #0006;color:#fff;font:700 15.5px Manrope,sans-serif}
.toca i{width:42px;height:42px;border-radius:50%;background:var(--oro);display:grid;place-items:center;flex:none;position:relative}
.toca i:before{content:"";border-left:14px solid var(--noche);border-top:8px solid transparent;border-bottom:8px solid transparent;margin-left:4px}
.toca i:after{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid var(--oro);animation:ond 2.2s infinite}
.toca small{font:700 12.5px Manrope,sans-serif;color:#FBF8F1b3;padding-left:8px;border-left:1px solid #FBF8F140}
@keyframes ond{0%{opacity:.9;transform:scale(.9)}100%{opacity:0;transform:scale(1.35)}}
.hero .btn{margin-top:22px}
.micro{margin-top:12px;font:600 14px/1.4 Manrope,sans-serif;color:#FBF8F1cc}
.micro b{color:var(--oro);font-weight:800}
.reservas{display:none;margin:10px auto 0;font:600 13.5px/1.35 Manrope,sans-serif;color:#FBF8F1cc;min-height:18px}
.reservas.ver{display:block}
/* ── regalo ── */
.regalo{background:var(--crema)}
.lista{list-style:none;margin:24px auto 0;display:grid;gap:12px;max-width:460px}
.lista li{display:flex;gap:14px;background:#fff;border-radius:18px;padding:18px;box-shadow:0 14px 30px -22px #1C334566}
.lista .n{flex:none;width:34px;height:34px;border-radius:50%;background:var(--lago);color:var(--oro);display:grid;place-items:center;font:800 16px Manrope,sans-serif}
.lista b{display:block;font:800 18px/1.25 Manrope,sans-serif;color:var(--noche)}
.lista p{font-size:15.5px;color:var(--gris);margin-top:4px}
.pie{text-align:center;margin-top:18px;font-weight:700;color:var(--lago)}
/* ── para quién ── */
.quien-es{display:grid;gap:12px;margin:24px auto 0;max-width:460px}
.col{border-radius:18px;padding:18px 18px 8px}
.col small{display:block;font:800 12px Manrope,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px}
.col ul{list-style:none}
.col li{padding:0 0 10px 28px;position:relative;font-weight:600;line-height:1.35}
.col li:before{position:absolute;left:0;top:0;font-weight:800}
.si{background:var(--lago);color:var(--papel)}.si small{color:var(--oro)}.si li:before{content:"✓";color:var(--oro)}
.no{border:1.5px dashed #C9BFAE;color:var(--gris)}.no li:before{content:"✕";color:#9C3626}
.no p{font-size:15px;padding:0 0 12px}
/* ── pruebas ── */
.pruebas{background:var(--papel)}
.cita{max-width:460px;margin:0 auto;text-align:center}
.cita+.cita{margin-top:34px;padding-top:30px;border-top:1px solid var(--linea)}
.cita blockquote{font:500 italic clamp(21px,5.6vw,26px)/1.32 Literata,Georgia,serif;color:var(--noche)}
.cita figcaption{margin-top:14px;display:flex;flex-direction:column;align-items:center;gap:4px}
.cita small{font-size:13px;color:var(--gris)}
.ver{display:inline-flex;align-items:center;gap:8px;border:0;background:none;font:800 16px Manrope,sans-serif;color:var(--lago);text-decoration:underline;text-underline-offset:4px}
.ver-p{width:26px;height:26px;border-radius:50%;background:var(--lago);display:grid;place-items:center}
.ver-p:after{content:"";border-left:9px solid var(--oro);border-top:6px solid transparent;border-bottom:6px solid transparent;margin-left:3px}
.grilla{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:30px auto 0;max-width:460px}
.grilla .t{position:relative;border:0;border-radius:12px;overflow:hidden;aspect-ratio:3/4;background:#ddd}
.grilla .t img{width:100%;height:100%;object-fit:cover}
.grilla .t b{position:absolute;left:0;right:0;bottom:0;padding:14px 4px 5px;font:700 12px Manrope,sans-serif;color:#fff;background:linear-gradient(#0000,#000a)}
.mas{display:block;margin:12px auto 0;border:0;background:none;font:700 15px Manrope,sans-serif;color:var(--lago);text-decoration:underline;text-underline-offset:3px}
.nota{text-align:center;font-size:12.5px;color:var(--gris);margin-top:8px}
/* ── Javo ── */
.javo{background:var(--noche);color:var(--papel)}
.javo h2{color:var(--papel)}.javo h2 em{color:var(--oro)}
.yo{width:132px;height:132px;border-radius:50%;object-fit:cover;object-position:{{FOTO_POS}};margin:0 auto 18px;border:3px solid var(--oro)}
.javo p{text-align:center;max-width:36ch;margin:14px auto 0;color:#FBF8F1e0}
.chips{list-style:none;display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:18px auto 0;max-width:420px}
.chips li{border:1.5px solid #E7C58388;color:var(--oro);border-radius:99px;padding:6px 12px;font:700 13.5px Manrope,sans-serif}
/* ── cómo sigue y dudas ── */
.pasos{list-style:none;margin:24px auto 0;max-width:440px;display:grid;gap:14px}
.pasos li{display:flex;gap:14px;align-items:flex-start;font-weight:600;line-height:1.4}
.pasos span{flex:none;width:30px;height:30px;border-radius:50%;border:2px solid var(--lago);color:var(--lago);display:grid;place-items:center;font:800 14px Manrope,sans-serif}
.dudas{max-width:460px;margin:26px auto 0}
.dudas details{border-bottom:1px solid var(--linea)}
.dudas summary{list-style:none;padding:16px 30px 16px 0;font:800 17px/1.3 Manrope,sans-serif;color:var(--noche);position:relative;cursor:pointer}
.dudas summary::-webkit-details-marker{display:none}
.dudas summary:after{content:"+";position:absolute;right:4px;top:12px;font-size:24px;color:var(--lago)}
.dudas details[open] summary:after{content:"–"}
.dudas p{padding:0 0 16px;color:var(--gris);font-size:16px}
.cierre{background:var(--crema);text-align:center}
.cierre .btn{margin-top:22px}
.legal{padding:26px 0 calc(34px + env(safe-area-inset-bottom));font-size:12px;line-height:1.5;color:#8A8F93;text-align:center}
.legal a{color:inherit}
/* ── barra fija del celular ── */
.fija{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:40;transform:translateY(140%);transition:transform .35s;max-width:420px;margin:0 auto}
.fija.ver{transform:none}
/* ── el formulario por pasos ── */
.qz{position:fixed;inset:0;z-index:60;display:none}
.qz.abierto{display:block}
.qz-bg{position:absolute;inset:0;background:#0E1B25cc;backdrop-filter:blur(3px)}
.qz-c{position:absolute;inset:0;background:var(--papel);display:flex;flex-direction:column;overflow:auto;-webkit-overflow-scrolling:touch}
@media(min-width:700px){.qz-c{inset:5vh auto auto 50%;transform:translateX(-50%);width:560px;max-height:90vh;border-radius:22px;box-shadow:0 40px 80px -30px #000}}
.qz-top{position:sticky;top:0;background:var(--papel);padding:14px 18px 10px;display:flex;align-items:center;gap:12px;z-index:2}
.qz-top img{width:38px;height:38px;border-radius:50%;object-fit:cover;object-position:{{FOTO_POS}}}
.qz-top p{flex:1;font:800 15px/1.2 Manrope,sans-serif;color:var(--noche)}
.qz-top p small{display:block;font:600 12.5px Manrope,sans-serif;color:var(--gris)}
.qz-x{border:0;background:none;font-size:30px;line-height:1;color:var(--gris);width:40px;height:40px}
.qz-bar{height:6px;background:var(--linea);margin:0 18px;border-radius:4px;overflow:hidden}
.qz-bar i{display:block;height:100%;width:0;background:var(--lago);transition:width .35s}
.qz-f{flex:1;padding:22px 20px 26px}
.qz-p{border:0;display:none;animation:ent .3s}
.qz-p.on{display:block}
@keyframes ent{from{opacity:0;transform:translateX(16px)}to{opacity:1;transform:none}}
.qz-n{font:700 13px Manrope,sans-serif;color:var(--lago);letter-spacing:.04em;margin-bottom:10px}
.dice{display:flex;gap:10px;align-items:flex-end;margin-bottom:6px}
.dice .av{flex:none;width:40px;height:40px;border-radius:50%;object-fit:cover;object-position:{{FOTO_POS}};border:2px solid var(--oro)}
.dice .qz-q{background:#fff;border:1px solid var(--linea);border-radius:20px 20px 20px 6px;padding:14px 16px;margin:0;box-shadow:0 12px 26px -20px #1C334580;font-size:clamp(20px,5.6vw,24px);text-wrap:pretty}
.qz-q,.qz-t{font:800 clamp(22px,6vw,27px)/1.2 Manrope,sans-serif;color:var(--noche);margin-bottom:8px;padding:0}
.qz-s{color:var(--gris);font-size:15.5px;margin-bottom:18px}
.campo{display:block;margin-top:14px;font:700 14px Manrope,sans-serif;color:var(--noche)}
.campo input{display:block;width:100%;margin-top:6px;min-height:54px;padding:12px 16px;border:1.5px solid #CFC5B5;border-radius:14px;background:#fff;font:600 17px Manrope,sans-serif;color:var(--tinta)}
.campo input:focus{outline:0;border-color:var(--lago);box-shadow:0 0 0 3px #2B4E6826}
.campo.err input{border-color:#9C3626}
.campo .e{display:none;font:600 13px Manrope,sans-serif;color:#9C3626;margin-top:5px}
.campo.err .e{display:block}
.seguro{display:flex;gap:8px;align-items:center;margin-top:14px;font:600 13px/1.35 Manrope,sans-serif;color:var(--gris)}
.ops{display:grid;gap:10px;margin-top:14px}
.op{display:block;position:relative}
.op input{position:absolute;opacity:0;pointer-events:none}
.op span{display:flex;align-items:center;min-height:58px;padding:12px 18px 12px 48px;border:1.5px solid #CFC5B5;border-radius:14px;background:#fff;font:700 16.5px/1.3 Manrope,sans-serif;color:var(--noche);position:relative;transition:border-color .15s,background .15s}
.op span:before{content:"";position:absolute;left:16px;top:50%;width:20px;height:20px;margin-top:-10px;border-radius:50%;border:2px solid #B9AE9C}
.op input:checked+span{border-color:var(--lago);background:#2B4E6812;transform:scale(.99)}
.op span:active{background:#2B4E680a}
.op input:checked+span:before{border:6px solid var(--lago)}
.op input:focus-visible+span{box-shadow:0 0 0 3px #2B4E6840}
.qz-nav{display:flex;gap:10px;margin-top:22px}
.qz-nav .btn{max-width:none;flex:1}
.atras{border:0;background:none;font:700 15px Manrope,sans-serif;color:var(--gris);padding:0 12px}
.qz-fin{display:none}
.qz-fin.on{display:block;animation:ent .3s}
.qz-cal{margin:16px -12px 0;min-height:560px;position:relative}
.qz-cal iframe{width:100%;border:0;min-height:560px;display:block}
.qz-cal .cargando{position:absolute;inset:40px 0 auto;text-align:center;color:var(--gris);font-weight:600}
.permiso{display:flex;gap:10px;align-items:flex-start;margin-top:16px;padding:14px;border-radius:14px;background:var(--crema);font:600 14px/1.4 Manrope,sans-serif;color:var(--gris)}
.permiso input{margin-top:3px;width:18px;height:18px;flex:none;accent-color:var(--lago)}
.permiso .ciudad{display:none;margin-top:8px;width:100%;min-height:44px;border:1.5px solid #CFC5B5;border-radius:10px;padding:8px 12px;font:600 15px Manrope,sans-serif}
.permiso.si-ciudad .ciudad{display:block}
.fuera{text-align:center}
.fuera .btn{margin-top:20px}
.fuera p:not(.qz-t){margin-top:10px;color:var(--gris)}
.fuera .qz-t{margin-top:4px}
.mock{position:relative;height:250px;margin:-6px -20px 14px;background:radial-gradient(70% 90% at 50% 100%,#2B4E68 0,#1C3345 75%);overflow:hidden;border-radius:0 0 28px 28px}
.mock:before{content:"";position:absolute;left:50%;bottom:-40px;width:280px;height:120px;margin-left:-140px;background:radial-gradient(closest-side,#E7C58355,#E7C58300)}
.mock .tel{position:absolute;z-index:3;left:50%;top:22px;width:132px;margin-left:-66px;aspect-ratio:9/19.5;border-radius:20px;background:#0B151D;padding:5px;box-shadow:0 26px 40px -18px #000;transform:rotate(3deg)}
.mock .tel img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:15px}
.mock .lb{position:absolute;bottom:-18px;width:78px;border-radius:3px 6px 6px 3px;box-shadow:-2px 0 0 #0003 inset,0 18px 28px -10px #000d}
.mock .lb1{left:calc(50% - 150px);transform:rotate(-14deg);bottom:-4px}
.mock .lb2{left:calc(50% - 104px);transform:rotate(-7deg);bottom:-24px;z-index:2}
.mock .lb3{left:calc(50% + 28px);transform:rotate(7deg);bottom:-26px;z-index:2}
.mock .lb4{left:calc(50% + 62px);transform:rotate(15deg);bottom:-8px}
.cinta{position:absolute;z-index:3;top:26px;left:-42px;transform:rotate(-35deg);background:#D7342C;color:#fff;font:800 11.5px/1 Manrope,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:8px 40px;box-shadow:0 6px 14px -6px #000a}
.trae{list-style:none;text-align:left;margin:16px auto 0;max-width:340px;display:grid;gap:8px}
.trae li{position:relative;padding-left:30px;font:700 15.5px/1.35 Manrope,sans-serif;color:var(--noche)}
.trae li:before{content:"";position:absolute;left:0;top:1px;width:20px;height:20px;border-radius:50%;background:var(--oro) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231C3345' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12.5l4 4 8-9'/%3E%3C/svg%3E") center/13px no-repeat}
.suave{font-size:14px}
.cuatro{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:18px 0 0;text-align:left}
.cuatro li{background:#fff;border-radius:18px;padding:14px;box-shadow:0 0 0 1px var(--linea) inset,0 18px 30px -24px #1C334588;display:flex;flex-direction:column;gap:3px}
.cuatro i{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;background:radial-gradient(circle at 30% 25%,#3A6585,#1C3345);margin-bottom:6px;box-shadow:0 0 0 1px #E7C58366}
.cuatro svg{width:20px;height:20px;fill:none;stroke:var(--oro);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.cuatro b{font:800 15.5px/1.2 Manrope,sans-serif;color:var(--noche)}
.cuatro span{font:600 13px/1.35 Manrope,sans-serif;color:var(--gris)}
.flota{position:absolute;z-index:4;padding:7px 12px;border-radius:99px;background:#FBF8F1e6;color:var(--noche);font:800 11.5px/1 Manrope,sans-serif;box-shadow:0 10px 24px -8px #000b;backdrop-filter:blur(6px);animation:flota 4s ease-in-out infinite alternate}
.flota:before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--oro);margin-right:6px;vertical-align:1px}
.f1{right:14px;top:58px}.f2{left:12px;top:120px;animation-delay:-2s}
@keyframes flota{from{transform:translateY(0)}to{transform:translateY(-6px)}}
dialog{border:0;padding:0;background:#000;border-radius:14px;max-width:min(92vw,420px);width:100%}
dialog::backdrop{background:#000c}
dialog video{width:100%;max-height:80vh;display:block}
dialog button{position:absolute;top:6px;right:8px;z-index:2;border:0;background:#0008;color:#fff;width:38px;height:38px;border-radius:50%;font-size:24px}
/* ═══ Capa premium (12 dic 18:29, TCD: más deluxe, menos plana, con efectos, sin más peso) ═══
   Todo es CSS: luz, profundidad, hilos de oro y una sola entrada al bajar. Sin imágenes nuevas. */
:root{--oro2:#F3DDA8;--oro3:#C99A4E;--sombra:0 1px 0 #ffffff0d inset,0 30px 60px -30px #0009}
body{background:var(--papel)}
.lomo{display:none}
.hero{background:
  radial-gradient(60% 40% at 85% 8%,#E7C5831f,transparent 70%),
  radial-gradient(90% 60% at 10% 0,#2F5C7E,transparent 70%),
  linear-gradient(180deg,#1F3C55 0,#152A3B 62%,#122434 100%);padding:18px 0 34px}
.hero:after{content:"";position:absolute;left:50%;top:0;width:min(560px,90%);height:1px;transform:translateX(-50%);background:linear-gradient(90deg,transparent,#E7C583aa,transparent)}
.marca{padding:7px 14px 7px 8px;border-radius:99px;background:#ffffff0a;border:1px solid #E7C58333;font-size:11.5px;letter-spacing:.2em}
h1{margin-top:18px;text-shadow:0 2px 30px #0006}
h1 em,.cierre h2 em{background:linear-gradient(100deg,var(--oro) 20%,var(--oro2) 45%,var(--oro) 60%,var(--oro3) 100%);-webkit-background-clip:text;background-clip:text;color:transparent;background-size:220% 100%;animation:brillo 4.5s 1s ease-in-out infinite alternate;padding-bottom:.06em}
@keyframes brillo{from{background-position:100% 0}to{background-position:0 0}}
.escena{position:relative;margin:24px 14px 0}
.aura{position:absolute;inset:8% 4% -4%;width:92%;height:96%;object-fit:cover;filter:blur(34px) saturate(1.5);opacity:.55;transform:scale(1.05);pointer-events:none}
.vid{border-radius:20px;box-shadow:0 0 0 1px #E7C58366,0 0 0 6px #ffffff08,0 40px 70px -30px #000e}
.vid:after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;pointer-events:none;background:linear-gradient(115deg,transparent 40%,#ffffff22 50%,transparent 60%) -150% 0/250% 100% no-repeat;animation:reflejo 6s 1.5s ease-in-out infinite}
@keyframes reflejo{0%,70%{background-position:-150% 0}100%{background-position:150% 0}}
.tapa:after{background:linear-gradient(180deg,#0E1B2540 0,transparent 30%,transparent 50%,#0E1B25c0 100%);inset:0}
.tapa-tag{left:14px;top:14px}
/* ── el video, nivel 2 ── */
.vid .pista{position:absolute;inset:0;z-index:0}
.tapa{z-index:2}
.poster{transition:opacity .6s}
.tapa:after{z-index:1;background:linear-gradient(90deg,#0E1B25a6 0,#0E1B2533 38%,transparent 55%),linear-gradient(180deg,#0E1B2559 0,transparent 26%,transparent 62%,#0E1B25b3 100%)}
.play{position:absolute;z-index:2;left:25%;top:50%;width:76px;height:76px;margin:-46px 0 0 -38px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,#F6E2B4,#E7C583 55%,#C99A4E);box-shadow:0 0 0 1px #fff6 inset,0 18px 40px -10px #000c,0 0 0 10px #E7C58326;transition:transform .25s}
.play:before,.play:after{content:"";position:absolute;inset:-10px;border-radius:50%;border:1.5px solid #E7C583aa;animation:ond 2.4s infinite}
.play:after{animation-delay:1.2s}
.play i{border-left:22px solid var(--noche);border-top:13px solid transparent;border-bottom:13px solid transparent;margin-left:6px}
.tapa:hover .play,.tapa:active .play{transform:scale(1.06)}
.toca{position:absolute;z-index:2;left:16px;width:auto;right:auto;bottom:14px;transform:none;display:flex;justify-content:flex-start;align-items:baseline;gap:8px;background:none;border:0;box-shadow:none;backdrop-filter:none;-webkit-backdrop-filter:none;padding:0;color:#fff;font:800 15px Manrope,sans-serif;text-shadow:0 2px 10px #000a}
.toca small{font:700 12.5px Manrope,sans-serif;color:#FBF8F1cc;padding:3px 7px;border-radius:5px;background:#0009;border:0;text-shadow:none}
.mudo-aviso{display:none}
/* sin sonido, andando solo */
.vid.mudo .poster{opacity:0}
.vid.mudo .pista video{object-fit:cover}
.vid.mudo .play,.vid.mudo .toca,.vid.mudo .tapa-tag{display:none}
.vid[data-falta] .play,.vid[data-falta] .toca,.vid[data-falta] .tapa-tag,.vid[data-falta] .avance{display:none}.vid[data-falta] .tapa{cursor:default}.firma{display:none}.vid[data-falta] .firma{display:flex;flex-direction:column;gap:4px;position:absolute;z-index:2;left:18px;bottom:18px;color:#FBF8F1;text-align:left;text-shadow:0 2px 12px #0009}.firma b{font:italic 500 24px/1 Literata,Georgia,serif;color:var(--oro)}.firma small{font:700 11.5px/1.2 Manrope,sans-serif;letter-spacing:.02em;opacity:.85}.vid[data-falta] .tapa:after{background:linear-gradient(90deg,#0E1B25cc 0,#0E1B2566 35%,transparent 55%)}.vid[data-falta] .poster{animation:none}
.vid.mudo .tapa:after{background:linear-gradient(180deg,#0E1B2500 40%,#0E1B2599 100%)}
.vid.mudo .mudo-aviso{position:absolute;z-index:2;left:50%;bottom:14px;transform:translateX(-50%);display:grid;grid-template-columns:auto auto;grid-template-rows:auto auto;column-gap:12px;align-items:center;text-align:left;padding:8px 18px 8px 8px;border-radius:99px;background:rgba(14,27,37,.62);border:1px solid #E7C58366;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);box-shadow:0 20px 40px -14px #000c;color:#fff;white-space:nowrap;animation:late 2.4s ease-in-out infinite}
.parlante{grid-row:1/3;width:44px;height:44px;border-radius:50%;background:var(--oro);display:grid;place-items:center}
.parlante svg{width:24px;height:24px;fill:none;stroke:var(--noche);stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.parlante svg path:first-child{fill:var(--noche)}
.mudo-aviso b{font:800 15.5px/1.2 Manrope,sans-serif}
.mudo-aviso small{display:flex;align-items:center;gap:8px;font:700 13px/1.2 Manrope,sans-serif;color:var(--oro)}
.mudo-aviso em{display:flex;align-items:center;gap:2px;height:14px}
.mudo-aviso s{width:3px;height:100%;border-radius:3px;background:var(--oro);transform:scaleY(.35);animation:onda 1s ease-in-out infinite alternate}
.mudo-aviso s:nth-child(2){animation-delay:-.6s}.mudo-aviso s:nth-child(3){animation-delay:-.3s}.mudo-aviso s:nth-child(4){animation-delay:-.8s}
@keyframes onda{to{transform:scaleY(1)}}
@keyframes late{0%,100%{box-shadow:0 20px 40px -14px #000c,0 0 0 0 #E7C58355}50%{box-shadow:0 20px 40px -14px #000c,0 0 0 10px #E7C58300}}
.avance{position:absolute;z-index:3;left:0;right:0;bottom:0;height:3px;background:#ffffff26;display:none}
.avance i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--oro3),var(--oro))}
.vid.mudo .avance{display:block}
/* con sonido */
.vid.on .tapa,.vid.on .avance{display:none}
.vid.on:after{display:none}
@media(min-width:700px){.escena{max-width:760px;margin:30px auto 0}}
.btn{background:linear-gradient(180deg,#F4DDA6 0,#E7C583 48%,#D9AF63 100%);box-shadow:0 1px 0 #fff9 inset,0 -2px 0 #0000001a inset,0 18px 34px -14px #E7C58399,0 6px 14px -6px #0007;position:relative;overflow:hidden;isolation:isolate}
.btn:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(110deg,transparent 35%,#ffffff8c 50%,transparent 65%) -200% 0/200% 100% no-repeat;animation:barrido 4.2s 2s ease-in-out infinite}
@keyframes barrido{0%,65%{background-position:-200% 0}100%{background-position:200% 0}}
.btn svg{transition:transform .25s}.btn:hover svg{transform:translateX(4px)}
.micro{letter-spacing:.01em}
section{position:relative}
h2{font-size:clamp(26px,7vw,36px);letter-spacing:-.025em}
/* para quién */
.quien-es{gap:14px}
.col{border-radius:22px;padding:22px 20px 12px}
.si{background:radial-gradient(120% 90% at 100% 0,#3A6585,transparent 60%),linear-gradient(160deg,#2B4E68,#1C3345);box-shadow:0 0 0 1px #E7C58340 inset,0 30px 50px -28px #1C3345cc}
.col li{padding-left:34px;margin-bottom:4px}
.si li:before{content:"";top:1px;width:22px;height:22px;border-radius:50%;background:var(--oro) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231C3345' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12.5l4 4 8-9'/%3E%3C/svg%3E") center/13px no-repeat;box-shadow:0 4px 10px -4px #E7C583}
.no{border:1px solid var(--linea);background:#fff;box-shadow:0 20px 40px -30px #1C334555}
.no li:before{content:"";top:3px;width:18px;height:18px;border-radius:50%;background:#F3E3DF url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%239C3626' stroke-width='3' stroke-linecap='round'%3E%3Cpath d='M7 7l10 10M17 7L7 17'/%3E%3C/svg%3E") center/11px no-repeat}
/* regalo */
.regalo{background:radial-gradient(70% 50% at 50% 0,#fff,transparent 70%),var(--crema)}
.lista li{border-radius:22px;padding:22px 20px;position:relative;overflow:hidden;box-shadow:0 0 0 1px #E3DACB inset,0 26px 40px -28px #1C334577}
.lista li:before{content:"";position:absolute;left:0;top:0;right:0;height:2px;background:linear-gradient(90deg,transparent,var(--oro),transparent)}
.lista .n{width:40px;height:40px;background:radial-gradient(circle at 30% 25%,#3A6585,#1C3345);box-shadow:0 0 0 1px #E7C58399,0 8px 16px -8px #1C3345;font-family:Literata,serif;font-style:italic;font-size:18px}
/* pruebas */
.cita blockquote:before{content:"“";display:block;font:500 72px/0.6 Literata,serif;color:var(--oro);margin-bottom:14px}
.grilla{gap:10px}
.grilla .t{border-radius:16px;box-shadow:0 18px 30px -20px #000a;transition:transform .3s}
.grilla .t:active{transform:scale(.97)}
.grilla .t:after{content:"";position:absolute;left:50%;top:42%;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;background:#FBF8F1d9 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M9 6.5v11l9-5.5z' fill='%231C3345'/%3E%3C/svg%3E") center/16px no-repeat;box-shadow:0 6px 14px -4px #0008}
/* Javo */
.javo{background:radial-gradient(70% 50% at 50% 0,#2F5C7E,transparent 70%),linear-gradient(180deg,#1C3345,#142839);overflow:hidden}
.yo{border:0;padding:4px;background:conic-gradient(from 200deg,var(--oro),var(--oro3),var(--oro2),var(--oro));box-shadow:0 0 60px -10px #E7C58366}
.chips li{background:#ffffff08;border-color:#E7C58355;backdrop-filter:blur(6px)}
/* cómo sigue */
.pasos{gap:0;position:relative}
.pasos:before{content:"";position:absolute;left:15px;top:14px;bottom:14px;width:1px;background:linear-gradient(var(--oro),var(--lago))}
.pasos li{padding:0 0 18px;position:relative}
.pasos span{background:var(--papel);border-color:var(--oro);color:var(--noche);box-shadow:0 0 0 4px var(--papel)}
.dudas{display:grid;gap:10px}
.dudas details{border:0;background:#fff;border-radius:16px;padding:0 18px;box-shadow:0 0 0 1px var(--linea) inset,0 14px 26px -22px #1C334566;transition:box-shadow .25s}
.dudas details[open]{box-shadow:0 0 0 1px #E7C583 inset,0 20px 34px -24px #1C334588}
.dudas summary:after{content:"";top:50%;right:2px;width:24px;height:24px;margin-top:-12px;border-radius:50%;background:var(--crema) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%232B4E68' stroke-width='2.6' stroke-linecap='round'%3E%3Cpath d='M12 6v12M6 12h12'/%3E%3C/svg%3E") center/14px no-repeat;transition:transform .3s}
.dudas details[open] summary:after{content:"";transform:rotate(45deg)}
/* cierre */
.cierre{background:radial-gradient(70% 60% at 50% 100%,#E7C58326,transparent 70%),linear-gradient(180deg,#1C3345,#122434);color:var(--papel)}
.cierre h2{color:var(--papel)}
.cierre .micro{color:#FBF8F1aa!important}
.legal{background:#122434;color:#FBF8F166}
/* barra fija con vidrio */
.btn.fija{position:fixed;margin:0 auto;width:auto;text-decoration:none}
.fija{box-shadow:0 1px 0 #fff9 inset,0 20px 40px -12px #000c,0 0 0 6px #12243466}
/* entrada al bajar: una sola, suave */
.rv{opacity:0;transform:translateY(18px);transition:opacity .8s cubic-bezier(.2,.8,.2,1),transform .8s cubic-bezier(.2,.8,.2,1)}
.rv.in{opacity:1;transform:none}
@media(min-width:900px){section{padding:70px 0}.hero{padding:22px 0 46px}.w{max-width:680px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<div class="lomo" aria-hidden="true"><i style="background:#2B4E68"></i><i style="background:#904932"></i><i style="background:#B08A3E"></i><i style="background:#4A979B"></i><i style="background:#2C4A38"></i></div>
<header class="hero">
  <p class="marca"><img src="{{CDN}}imgs/organico/logo-chico.webp" alt="" width="20" height="20">Tu Clínica Digital</p>
  <div class="w">
    <h1 id="titular">{{H1}}</h1>
    <p class="bajada" id="eyebrow">{{EYEBROW}}</p>
  </div>
  <div class="escena">
    <img class="aura" src="{{TAPA}}" alt="" aria-hidden="true">
    {{VIDEO}}
  </div>
  <div class="w">
    <button type="button" class="btn" data-abre="arriba">{{BOTON}} <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
    <p class="micro" id="micro">Sin costo · <b>{{CUPOS}}</b></p>
    <p class="reservas" id="reservas" aria-live="polite"></p>
  </div>
</header>

<section><div class="w">
  <h2>Es un regalo, <em>pero no es para cualquiera.</em></h2>
  <div class="quien-es">
    <div class="col si"><small>Es para ti si</small><ul>{{SI}}</ul></div>
    <div class="col no"><small>No es para ti si</small><ul>{{NO}}</ul><p>{{NO_PIE}}</p></div>
  </div>
</div></section>

<section class="regalo"><div class="w">
  <h2>{{REGALO_T}}</h2>
  <ul class="lista">{{REGALO}}</ul>
  <p class="pie">{{REGALO_PIE}}</p>
</div></section>

<section class="pruebas"><div class="w">
  {{CITA}}
  {{CITA2}}
  <div class="grilla" id="grilla">{{CASOS}}</div>
  <button type="button" class="mas" id="mas">Ver más videos</button>
  <p class="nota">Personas reales que trabajaron conmigo · Los resultados varían</p>
</div></section>

<section class="javo"><div class="w">
  <img class="yo" src="{{FOTO}}" alt="Javo Katz" width="264" height="264" loading="lazy">
  <h2>Hola, soy <em>Javo Katz.</em></h2>
  <p>Vengo de una familia de psicólogos, terapeutas y médicos. Hace más de 6 años trabajo con profesionales de la salud.</p>
  <ul class="chips"><li>Mentor de negocios digitales</li><li>Abogado</li><li>Experto en IA</li><li>Escritor de 8 libros</li></ul>
</div></section>

<section><div class="w">
  <h2>Cómo <em>sigue</em></h2>
  <ol class="pasos">{{PASOS}}</ol>
  <div class="dudas">{{FAQ}}</div>
</div></section>

<section class="cierre"><div class="w">
  <h2>{{H1}}</h2>
  <button type="button" class="btn" data-abre="cierre">{{BOTON}}</button>
  <p class="micro" style="color:var(--gris)">Sin costo · {{CUPOS}}</p>
</div></section>

<footer class="legal"><div class="w">
  <p>Programa de formación y mentoría en negocios. Los resultados dependen del trabajo de cada profesional y no garantizamos ingresos: los testimonios son casos reales, no un promedio ni una promesa. Este sitio no forma parte de Meta ni está avalado por Meta.</p>
  <p style="margin-top:8px"><a href="/terminos">Términos y condiciones</a> · <a href="/privacidad">Política de privacidad</a></p>
</div></footer>

<button type="button" class="btn fija" id="fija" data-abre="barra">{{BOTON}}</button>

<div class="qz" id="qz" role="dialog" aria-modal="true" aria-label="Reservar la llamada">
 <div class="qz-bg" data-cierra></div>
 <div class="qz-c">
  <div class="qz-top"><img src="{{FOTO}}" alt="" width="38" height="38"><p>Javo Katz<small>Reserva tu llamada · 1 minuto</small></p><button type="button" class="qz-x" data-cierra aria-label="Cerrar">×</button></div>
  <div class="qz-bar"><i id="qz-bar"></i></div>
  <form class="qz-f" id="qz-f" novalidate>
   <fieldset class="qz-p on" data-p="0">
    <p class="qz-n">Paso 1 de {{QZ_N}}</p>
    <div class="dice"><img class="av" src="{{FOTO}}" alt="" width="40" height="40"><p class="qz-q">¡Hola! ¿A dónde te envío la confirmación?</p></div>
    <p class="qz-s">Así te llega el horario y el link de la llamada.</p>
    <label class="campo" data-c="nombre">Tu nombre<input name="nombre" type="text" autocomplete="name" placeholder="Nombre y apellido" required><span class="e">Escribe tu nombre.</span></label>
    <label class="campo" data-c="email">Tu correo<input name="email" type="email" inputmode="email" autocomplete="email" placeholder="tu@correo.com" required><span class="e">Revisa tu correo.</span></label>
    <label class="campo" data-c="telefono">Tu WhatsApp<input name="telefono" type="tel" inputmode="tel" autocomplete="tel" placeholder="+54 9 11 1234 5678" required><span class="e">Escribe tu WhatsApp con el código de tu país.</span></label>
    <p class="seguro"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>Solo lo uso para tu llamada. No lo comparto.</p>
   </fieldset>
   {{QZ_PREGUNTAS}}
   <div class="qz-fin" id="qz-si">
    <div class="dice"><img class="av" src="{{FOTO}}" alt="" width="40" height="40"><p class="qz-q" id="qz-si-t">Listo. Elige el día y la hora de tu llamada.</p></div>
    <p class="qz-s" id="qz-si-s">Son {{MIN}} minutos por videollamada, sin costo. Toca un día para ver las horas.</p>
    <div class="qz-cal" id="qz-cal"><p class="cargando">Cargando los horarios…</p></div>
    <label class="permiso" id="permiso"><input type="checkbox" id="permiso-ok"><span>Si reservo, pueden mostrar en esta página mi primer nombre y mi ciudad.<input class="ciudad" id="permiso-ciudad" type="text" placeholder="Tu ciudad" autocomplete="address-level2"></span></label>
   </div>
   <div class="qz-fin fuera" id="qz-no">
    <div class="mock" aria-hidden="true"><span class="cinta" id="cinta" hidden></span>
     <div class="tel"><img src="{{CDN}}imgs/app/dia1.webp" alt="" loading="lazy"></div>
     <img class="lb lb1" src="{{CDN}}imgs/tapas/bosque-chica.webp" alt="" loading="lazy"><img class="lb lb2" src="{{CDN}}imgs/tapas/sanadores-chica.webp" alt="" loading="lazy">
 <span class="flota f1">Juego del Sur</span><span class="flota f2">Comunidad Sanadores Libres</span>
     <img class="lb lb3" src="{{CDN}}imgs/tapas/libertades-chica.webp" alt="" loading="lazy"><img class="lb lb4" src="{{CDN}}imgs/tapas/rio-chica.webp" alt="" loading="lazy"></div>
    <p class="qz-t">Gracias, <span class="qz-nom"></span>. {{NO_T}}</p>
    <p>{{NO_P}}</p>
    <ul class="cuatro">
     <li><i><svg viewBox="0 0 24 24"><rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/></svg></i><b>La app</b><span>Tu camino, día a día, con el Mentor con IA</span></li>
     <li><i><svg viewBox="0 0 24 24"><path d="M4 5.5C6.5 4 9.5 4 12 6c2.5-2 5.5-2 8-.5v13c-2.5-1.5-5.5-1.5-8 .5-2.5-2-5.5-2-8-.5z"/><path d="M12 6v13.5"/></svg></i><b>Los 8 libros</b><span>Escritos para los que sanan</span></li>
     <li><i><svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="4"/><circle cx="8.5" cy="8.5" r="1.3"/><circle cx="15.5" cy="15.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/></svg></i><b>Los juegos</b><span>Para ordenar tu consulta jugando</span></li>
     <li><i><svg viewBox="0 0 24 24"><circle cx="9" cy="8.5" r="3"/><circle cx="16.5" cy="9.5" r="2.4"/><path d="M3.5 19c.6-3.2 2.9-5 5.5-5s4.9 1.8 5.5 5M14.5 14.2c2.6-.5 5 1 5.8 4.3"/></svg></i><b>La comunidad</b><span>Sanadores Libres, entre colegas</span></li>
    </ul>
    <a class="btn" id="qz-libros" href="https://tuclinica.digital/libros">Conocer mi Colección Libres</a>
    <p class="suave">{{NO_FIN}}</p>
   </div>
   <div class="qz-nav" id="qz-nav"><button type="button" class="atras" id="qz-atras" hidden>Atrás</button><button type="submit" class="btn" id="qz-go">Seguir</button></div>
  </form>
 </div>
</div>

<dialog id="dlg"><button type="button" aria-label="Cerrar">×</button><video controls playsinline></video></dialog>

<script>
(function(){
var C={{CFG}},d=document,$=function(s){return d.querySelector(s)},P=C.pixel;
function px(ev,data,std){if(window.fbq){fbq(std?'trackSingle':'trackSingleCustom',P,ev,data||{});}if(window.tcdCl)tcdCl(ev);}
var Q=new URLSearchParams(location.search),UTM={};
Q.forEach(function(v,k){if(/^utm_|^fbclid$|^gclid$/.test(k))UTM[k]=v.slice(0,120);});
try{var g=JSON.parse(sessionStorage.getItem('tcd_utm')||'{}');for(var k in g)if(!UTM[k])UTM[k]=g[k];sessionStorage.setItem('tcd_utm',JSON.stringify(UTM));}catch(e){}

/* ── el video ── */
var V=$('.vid'),pista=V&&V.querySelector('.pista');
function embed(mudo){
  var W=V.dataset.wistia,Y=V.dataset.yt;
  if(W)return '<iframe src="https://fast.wistia.net/embed/iframe/'+W+'?autoPlay=true&playsinline=true'+(mudo?'&muted=true&silentAutoPlay=allow&endVideoBehavior=loop&playbar=false&volumeControl=false&fullscreenButton=false&playButton=false&smallPlayButton=false&settingsControl=false&controlsVisibleOnLoad=false':'&time=0')+'" allow="autoplay; fullscreen" allowfullscreen title="Video" tabindex="-1"></iframe>';
  if(Y)return '<iframe src="https://www.youtube-nocookie.com/embed/'+Y+'?autoplay=1&playsinline=1&rel=0&modestbranding=1'+(mudo?'&mute=1&controls=0&loop=1&playlist='+Y:'')+'" allow="autoplay; encrypted-media; fullscreen" allowfullscreen title="Video" tabindex="-1"></iframe>';
  return '';
}
function conSonido(){
  if(V.dataset.mp4){var v=pista.querySelector('video');
    if(!v){pista.innerHTML='<video src="'+V.dataset.mp4+'" playsinline></video>';v=pista.querySelector('video');}
    v.muted=false;v.loop=false;v.controls=true;try{v.currentTime=0;}catch(e){}var pp=v.play();if(pp&&pp.catch)pp.catch(function(){});}
  else pista.innerHTML=embed(false);
  V.classList.remove('mudo');V.classList.add('on');px('VideoPlay',{mudo_antes:V.dataset.mudo?'si':'no'});
}
if(V&&!V.dataset.falta){
  V.querySelector('.tapa').addEventListener('click',conSonido);
  /* arranca solo y sin sonido cuando la página ya cargó (no compite con lo primero que se ve). No con «ahorro de datos». */
  var ahorro=navigator.connection&&navigator.connection.saveData;
  var solo=function(){if(ahorro||V.classList.contains('on'))return;V.dataset.mudo='1';
    if(V.dataset.mp4){pista.innerHTML='<video src="'+V.dataset.mp4+'" muted autoplay loop playsinline preload="auto"></video>';
      var v=pista.querySelector('video'),bar=V.querySelector('.avance i');v.muted=true;
      v.addEventListener('playing',function(){if(!V.classList.contains('on'))V.classList.add('mudo');},{once:true});
      v.addEventListener('timeupdate',function(){if(v.duration)bar.style.width=(v.currentTime/v.duration*100)+'%';});}
    else{pista.innerHTML=embed(true);setTimeout(function(){if(!V.classList.contains('on'))V.classList.add('mudo');},1800);}
  };
  if(d.readyState==='complete')setTimeout(solo,500);else addEventListener('load',function(){setTimeout(solo,500);});
}

/* ── entrada al bajar ── */
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
  d.querySelectorAll('section .w>*').forEach(function(el){el.classList.add('rv');io.observe(el);});
}

/* ── testimonios ── */
var dlg=$('#dlg'),vv=dlg.querySelector('video'),vistos={};
function cierraV(){vv.pause();vv.removeAttribute('src');vv.load();if(dlg.open)dlg.close();}
function abreV(t){vv.src=t.dataset.src;dlg.showModal();var p=vv.play();if(p&&p.catch)p.catch(function(){});
  var n=t.dataset.nombre;if(!vistos[n]){vistos[n]=1;px('TestimonioVisto',{nombre:n});}}
d.querySelectorAll('#grilla .t').forEach(function(t){t.addEventListener('click',function(){abreV(t)})});
d.querySelectorAll('[data-ver]').forEach(function(b){b.addEventListener('click',function(){var t=d.querySelector('#grilla .t[data-nombre="'+b.dataset.ver+'"]');if(t)abreV(t);});});
dlg.querySelector('button').addEventListener('click',cierraV);dlg.addEventListener('cancel',cierraV);dlg.addEventListener('click',function(e){if(e.target===dlg)cierraV();});
$('#mas').addEventListener('click',function(){d.querySelectorAll('#grilla .t[hidden]').forEach(function(t){t.hidden=false});this.remove();});

/* ── barra fija: aparece cuando el botón de arriba ya no se ve ── */
var fija=$('#fija'),hb=$('.hero .btn'),cb=$('.cierre .btn');
/* Se esconde apenas asoma el cierre (su botón, el texto legal o el pie), para que nunca haya dos botones a la vez.
   IntersectionObserver además del scroll: dentro del navegador de Instagram el último scroll a veces no llega (12 dic). */
var cs=d.querySelector('.cierre'),vH=function(){return (window.visualViewport&&window.visualViewport.height)||innerHeight;},heroFuera=0,cierreVe=0;
function pinta(){var r=hb.getBoundingClientRect(),h=vH();heroFuera=r.bottom<0||r.top>h-20;cierreVe=cs.getBoundingClientRect().top<h-40;fija.classList.toggle('ver',heroFuera&&!cierreVe);}
d.addEventListener('scroll',pinta,{passive:true,capture:true});addEventListener('resize',pinta);if(window.visualViewport)visualViewport.addEventListener('resize',pinta);
if(window.IntersectionObserver){new IntersectionObserver(pinta,{threshold:[0,.01,1]}).observe(hb);new IntersectionObserver(pinta,{threshold:[0,.01]}).observe(cs);}
pinta();

/* ── movimiento real 2: reservas de la semana (site/movimiento-<ruta>.json, solo si está al día y hay algo que mostrar) ── */
(function(){
  fetch('https://raw.githubusercontent.com/learners417/landings/main/site/movimiento-'+C.ruta+'.json',{cache:'no-store',credentials:'omit'})
  .then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(m){
    if(!m||!m.actualizado||Date.now()-Date.parse(m.actualizado)>36*36e5)return;
    var el=$('#reservas'),txt=[];
    if(m.semana>=3)txt.push(m.semana+' '+(C.vertical==='centros'?'centros reservaron':'profesionales reservaron')+' su llamada esta semana');
    var r=(m.recientes||[]).filter(function(x){return x&&x.nombre;});
    if(!txt.length&&!r.length)return;
    el.classList.add('ver');var i=0;
    function rota(){var x=r[i%r.length];el.textContent=x?(x.nombre+(x.ciudad?', de '+x.ciudad:'')+', reservó '+x.cuando):txt[0];i++;}
    if(r.length){rota();if(r.length>1||txt.length)setInterval(function(){if(txt.length&&i%(r.length+1)===r.length){el.textContent=txt[0];i++;}else rota();},5000);}
    else el.textContent=txt[0];
  }).catch(function(){});
})();

/* ── el formulario por pasos ── */
var qz=$('#qz'),f=$('#qz-f'),ps=[].slice.call(f.querySelectorAll('.qz-p')),i=0,go=$('#qz-go'),atras=$('#qz-atras'),bar=$('#qz-bar'),abierto=0,origen='',fin=0,D={},guardado={};
try{D=JSON.parse(localStorage.getItem('tcd_agenda')||'{}')||{};}catch(e){D={};}
['nombre','email','telefono'].forEach(function(k){if(D[k])f.elements[k].value=D[k];});
function paso(n){i=n;ps.forEach(function(p,k){p.classList.toggle('on',k===i&&!fin);});atras.hidden=i===0||!!fin;
  bar.style.width=(fin?100:(i/(ps.length))*100+4)+'%';go.hidden=!!fin||i>0&&!ps[i].querySelector('input:checked');
  if(!fin&&i>0)go.textContent='Seguir';$('.qz-c').scrollTop=0;}
function abre(e){origen=e&&e.currentTarget?e.currentTarget.dataset.abre:'';qz.classList.add('abierto');d.body.style.overflow='hidden';
  if(!abierto){abierto=1;px('QuizAbierto',{origen:origen});px('CTA',{ubicacion:origen});}
  paso(i);if(i===0&&!fin)setTimeout(function(){var x=f.elements.nombre;if(!x.value)x.focus();},120);
  if(history.pushState&&location.hash!=='#reservar')history.pushState(null,'','#reservar');}
function cierra(){qz.classList.remove('abierto');d.body.style.overflow='';}
d.querySelectorAll('[data-abre]').forEach(function(b){b.addEventListener('click',abre);});
qz.querySelectorAll('[data-cierra]').forEach(function(b){b.addEventListener('click',function(){if(location.hash==='#reservar')history.back();else cierra();});});
addEventListener('popstate',function(){if(qz.classList.contains('abierto'))cierra();});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&qz.classList.contains('abierto'))cierra();});
if(location.hash==='#reservar')setTimeout(abre,300);

/* Guarda cada paso en GHL (flujo con disparador Inbound Webhook). Va como formulario simple: sin CORS, no frena a la persona. */
function guarda(etapa){
  D.etapa=etapa;try{localStorage.setItem('tcd_agenda',JSON.stringify(D));}catch(e){}
  if(!C.captura)return;
  var nom=(D.nombre||'').trim().split(/\s+/),b={etapa:etapa,pagina:C.ruta,vertical:C.vertical,
    first_name:nom[0]||'',last_name:nom.slice(1).join(' '),email:D.email||'',phone:D.telefono||'',canal:UTM.utm_source||'directo'};
  for(var k in UTM)b[k]=UTM[k];
  for(var k2 in D)if(['nombre','email','telefono','etapa'].indexOf(k2)<0)b[k2]=D[k2];
  b.url=location.href.split('#')[0];
  /* JSON: el disparador Inbound Webhook de GHL lo lee directo (probado 12 dic: CORS permite JSON desde el navegador). */
  try{fetch(C.captura,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b),keepalive:true}).catch(function(){});}catch(e){}
}
function err(c,mal){var l=f.querySelector('[data-c='+c+']');l.classList.toggle('err',mal);return !mal;}
function datosOk(){
  var n=f.elements.nombre.value.trim(),m=f.elements.email.value.trim(),t=f.elements.telefono.value.trim();
  var a=err('nombre',n.length<2),b=err('email',!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m)),c=err('telefono',t.replace(/\D/g,'').length<8);
  if(a&&b&&c){D.nombre=n;D.email=m;D.telefono=t;return true;}
  var x=f.querySelector('.campo.err input');if(x)x.focus();return false;
}
function resp(){var a={};ps.slice(1).forEach(function(p){var c=p.querySelector('input:checked');if(c)a[c.name]=c.value;});return a;}
function termina(){
  var a=resp();for(var k in a)D[k]=a[k];
  var no=(function(a){return {{NO_CALIFICA}};})(a);
  fin=1;paso(i);go.hidden=true;
  d.querySelectorAll('.qz-nom').forEach(function(s){s.textContent=(D.nombre||'').split(' ')[0];});
  if(no){D.califica='no';guarda('no-califica');px('NoCalifica',{pagina:C.ruta});
    $('#qz-libros').href='https://tuclinica.digital/libros?desde='+C.ruta+'&via=formulario';
    var pr=C.promo||{},hoy=new Date(Date.now()-3*36e5).toISOString().slice(0,10);
    if(Q.get('promo')==='1'||(pr.activa&&hoy>=pr.desde&&hoy<=pr.hasta)){var ci=$('#cinta');ci.textContent=pr.texto;ci.hidden=false;}
    $('#qz-no').classList.add('on');return;}
  D.califica='si';guarda('completo');px('QuizCompleto',{pagina:C.ruta});
  $('#qz-si-t').textContent='Listo, '+(D.nombre||'').split(' ')[0]+'. Elige el día y la hora de tu llamada.';
  $('#qz-si').classList.add('on');
  precarga();
}
/* El calendario se pide apenas deja sus datos (escondido), así al final aparece al instante. */
var calPedido=0;
function precarga(){if(calPedido)return;calPedido=1;
  var nom=(D.nombre||'').trim().split(/\s+/),p=new URLSearchParams();
  p.set('first_name',nom[0]||'');p.set('last_name',nom.slice(1).join(' '));p.set('full_name',D.nombre||'');p.set('email',D.email||'');p.set('phone',D.telefono||'');
  for(var u in UTM)p.set(u,UTM[u]);
  var fr=d.createElement('iframe');fr.title='Calendario para reservar tu llamada';fr.setAttribute('allow','payment');fr.scrolling='no';
  fr.src='https://api.leadconnectorhq.com/widget/booking/'+C.cal+'?'+p.toString();
  fr.addEventListener('load',function(){var c=$('#qz-cal .cargando');if(c)c.remove();});
  $('#qz-cal').appendChild(fr);
}
f.addEventListener('change',function(e){
  if(e.target.type!=='radio')return;go.hidden=false;
  setTimeout(function(){if(i<ps.length-1)paso(i+1);else termina();},260);
});
atras.addEventListener('click',function(){if(i>0)paso(i-1);});
f.addEventListener('submit',function(e){e.preventDefault();
  if(i===0){if(!datosOk())return;
    if(!guardado.datos){guardado.datos=1;guarda('datos');px('Lead',{content_name:C.ruta},true);}
    paso(1);setTimeout(precarga,400);return;}
  if(!ps[i].querySelector('input:checked'))return;
  if(i<ps.length-1)paso(i+1);else termina();
});
/* el permiso para mostrar su nombre y ciudad: se guarda aparte */
var pok=$('#permiso-ok'),pc=$('#permiso-ciudad');
pok.addEventListener('change',function(){$('#permiso').classList.toggle('si-ciudad',pok.checked);if(pok.checked)pc.focus();D.muestra_reserva=pok.checked?'si':'no';guarda('permiso');});
pc.addEventListener('change',function(){D.ciudad=pc.value.trim().slice(0,60);guarda('permiso');});

/* ── el calendario de GHL: altura y aviso de reserva ── */
addEventListener('message',function(e){
  if(!/leadconnectorhq|msgsndr/.test(e.origin||''))return;var m=e.data,fr=$('#qz-cal iframe');
  if(typeof m==='string'&&m.indexOf('highlevel.setHeight')>-1){try{var h=JSON.parse(m)[1].height;if(fr&&h>300)fr.style.minHeight=h+'px';}catch(x){}}
  else if(m&&typeof m==='object'){var h2=m.height||m.iframeHeight;if(fr&&typeof h2==='number'&&h2>300)fr.style.minHeight=h2+'px';}
  var s=String(typeof m==='string'?m:(m&&(m.type||m.event))||'').toLowerCase();
  if((s.indexOf('book')>-1||s.indexOf('appointment')>-1)&&!window.__tcdAgendaWeb){window.__tcdAgendaWeb=1;px('AgendaWeb',{value:0,currency:'USD'});guarda('agendo');}
});
})();
</script>
</body></html>
'''

if __name__ == '__main__':
    for ruta, o in PAGINAS.items():
        arma(ruta, o)
        print('ok', ruta)
