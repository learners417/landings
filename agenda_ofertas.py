"""Arma las dos páginas cortas de agenda de diciembre 2026 a partir de fijas/diagnostico.html.
   python3 agenda_ofertas.py  ->  fijas/enero-cobrado.html y fijas/programa-de-tu-centro.html
   Después: python3 publicar.py (las copia a site/). Sin precios ni cupos: se dicen en la llamada."""
import re, pathlib
ECO = pathlib.Path(__file__).parent
BASE = (ECO / 'fijas' / 'diagnostico.html').read_text(encoding='utf-8')

def cambia(s, viejo, nuevo, veces=1):
    assert s.count(viejo) >= 1, 'no encontré: ' + viejo[:60]
    return s.replace(viejo, nuevo) if veces == 0 else s.replace(viejo, nuevo, veces)

def entre(s, desde, hasta, nuevo):
    a = s.index(desde); b = s.index(hasta, a) + len(hasta)
    return s[:a] + nuevo + s[b:]

def arma(o):
    s = BASE
    desc = o['desc']
    s = cambia(s, '<title>Tu Clínica Digital · Javo Katz</title>', '<title>%s · Javo Katz</title>' % o['titulo'])
    s = cambia(s, 'content="Tu Clínica Digital · Javo Katz"', 'content="%s · Javo Katz"' % o['titulo'])
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*(")', lambda m: m.group(1) + desc + m.group(2), s)
    s = cambia(s, "content_name:'vsl-diagnostico'", "content_name:'agenda-%s'" % o['ruta'])
    s = cambia(s, "{pagina:'diagnostico'}", "{pagina:'%s'}" % o['ruta'])
    s = cambia(s, 'desde=diagnostico', 'desde=' + o['ruta'], 0)
    # primera pantalla
    s = entre(s, '<h1 id="titular">', '</h1>', '<h1 id="titular">%s</h1>' % o['h1'])
    s = entre(s, '<p id="bajada">', '</p>', '<p id="bajada">%s</p>' % o['bajada'])
    s = cambia(s, '<i></i>Día 90</span>', '<i></i>Enero</span>')
    # sin video: en su lugar, qué pasa en la llamada, con la foto de Javo chica como firma.
    pasos = ''.join('<li><b>%d</b><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(o['pasos']))
    s = entre(s, '<div class="video" id="vsl">', '</button>\n    </div>',
        '<div class="llamada"><p class="ll-t">%s</p><ol>%s</ol>'
        '<div class="ll-f"><img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/vsl/portada-a-m169.webp" alt="Javo Katz" width="56" height="56" decoding="async">'
        '<p><strong>Javo Katz</strong>La llamada es conmigo, no con un vendedor.</p></div></div>'
        '<div id="vsl" style="display:none"><button type="button" id="vsl-son" hidden></button>\n    </div>' % (o['pasos_t'], pasos))
    s = cambia(s, '</style>', '.llamada{max-width:640px;margin:18px auto 0;padding:20px 20px 16px;border:1px solid #E7C58355;border-radius:16px;background:#ffffff0d;text-align:left;color:#F4EEE3;position:relative;z-index:2}'
        '.ll-t{margin:0 0 12px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#E7C583;font-weight:700}'
        '.llamada ol{list-style:none;margin:0;padding:0;display:grid;gap:12px}.llamada li{display:flex;gap:12px;align-items:flex-start;font-size:17px;line-height:1.4}'
        '.llamada li b{flex:none;width:28px;height:28px;border-radius:50%;background:#E7C583;color:#10263A;display:grid;place-items:center;font-size:15px}'
        '.ll-f{display:flex;gap:12px;align-items:center;margin-top:16px;padding-top:14px;border-top:1px solid #E7C58333}'
        '.ll-f img{width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:50% 25%;flex:none}'
        '.ll-f p{margin:0;font-size:14px;line-height:1.35;color:#F4EEE3cc}.ll-f strong{display:block;color:#F4EEE3;font-size:15px}</style>', 1)
    s = entre(s, '<p class="guia">', '</p>', '<p class="guia">%s</p>' % o['guia'])
    s = cambia(s, '>Agendar mi diagnóstico sin costo</a>', '>%s</a>' % o['boton'], 0)
    s = entre(s, '<p class="micro">', '</p>', '<p class="micro">%s</p>' % o['micro'])
    # agenda
    s = entre(s, '<div class="ag-cab"><h2>Elige tu horario</h2>', '</div><div class="ag-cal">',
        '<div class="ag-cab"><h2>Elige tu horario</h2>\n  <p class="suba">%s</p>\n  <p class="sub">%s<br><strong>Toca un día para ver las horas.</strong></p>\n  </div><div class="ag-cal">' % (o['fecha'], o['sub']))
    s = cambia(s, 'title="Calendario para agendar tu diagnóstico"', 'title="Calendario para agendar tu llamada"')
    s = cambia(s, 'FWSjxWxwv7BOYkd40xLA', o['cal'], 0)
    # casos
    s = entre(s, '<h2 class="rv">Algunos <em>casos de éxito.</em></h2>', '</h2>', '<h2 class="rv">%s</h2>' % o['casos'])
    # preguntas
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>\n  ' % p for p in o['faq'])
    s = entre(s, '<h2 style="margin-bottom:14px">Antes de agendar</h2>', '<p class="wa-p">¿Te quedó otra duda?',
        '<h2 style="margin-bottom:14px">Antes de agendar</h2>\n  ' + faq + '<p class="wa-p">¿Te quedó otra duda?')
    # cierre
    s = entre(s, '<div class="w final"><h2 class="rv">', '</h2>', '<div class="w final"><h2 class="rv">%s</h2>' % o['cierre'])
    s = entre(s, '<p class="suba">El 1 de enero suben los precios.', '</p>', '<p class="suba">%s</p>' % o['fecha'])
    s = entre(s, '<p>Programa de formación y mentoría en negocios', '</p>', '<p>%s La inversión se informa en la llamada, antes de cualquier pago.</p>' % o['legal'])
    s = entre(s, '<p>Reembolsos:', '</p>', '<p>Reembolsos: No ofrecemos reembolsos. La garantía es de acompañamiento y se explica en la llamada.</p>')
    s = cambia(s, 'las cifras que aparecen son casos reales de clientes, no un promedio ni una promesa.', 'los testimonios son casos reales de clientes, no un promedio ni una promesa.')
    if o.get('sin_wa'):   # el formulario de WhatsApp pregunta por la profesión: no aplica a un centro
        s = cambia(s, '</head>', '<style>.wa-p,.waf,.waf-msg{display:none!important}</style>\n</head>')
    (ECO / 'fijas' / (o['ruta'] + '.html')).write_text(s, encoding='utf-8')
    print(o['ruta'], len(s))

arma(dict(
    ruta='enero-cobrado', cal='xOi4KZWqWXpIxv6EQCtd',
    titulo='Enero cobrado',
    desc='En 30 minutos te escribo el mensaje con el que vas a ofrecerle tu programa a tus pacientes. Para profesionales de la salud que atienden 1 a 1.',
    h1='Empieza enero con pacientes <em>que ya pagaron.</em>',
    bajada='Para profesionales de la salud que atienden 1 a 1 y cobran por sesión.',
    guia='En 30 minutos te escribo el mensaje con el que vas a ofrecerle tu programa a tus pacientes. Te lo llevas aunque no sigamos.',
    boton='Elegir mi horario',
    pasos_t='En la llamada · 30 minutos',
    pasos=['Me cuentas cómo trabajas hoy y a quién atiendes.','Te digo qué programa armaría yo con lo que ya haces. Esa idea te la llevas igual.','Si te sirve, te cuento cómo te lo dejo listo el 16 y 17 de diciembre.'],
    micro='30 minutos conmigo · Sin costo · Por videollamada',
    fecha='Agenda abierta hasta el martes 15 de diciembre. El 18 me tomo unos días.',
    sub='En la llamada vemos qué programa puedes ofrecer en enero, a quién de tu lista escribirle primero, y te escribo el mensaje.',
    casos='Con quienes <em>ya trabajé.</em>',
    faq=[('¿Qué pasa en la llamada?', 'Son 30 minutos, tú y yo, por videollamada. Miramos cómo trabajas hoy, definimos qué programa puedes ofrecer en enero y te escribo el mensaje para ofrecérselo a tus pacientes. Te lo llevas escrito aunque no sigamos.'),
         ('¿Qué es Enero cobrado?', 'Dos días de trabajo conmigo, el 16 y 17 de diciembre. Queda tu programa armado, tu página con el cobro publicada y tus mensajes enviados a tus propios pacientes, antes de las fiestas. No es un curso: no te llevas tareas.'),
         ('¿Cuánto cuesta?', 'Te lo digo en la llamada, cuando ya conozco tu caso y sé si te sirve.'),
         ('¿Necesito seguidores o anuncios?', 'No. Se le ofrece a las personas que ya confían en ti: tus pacientes actuales y los que atendiste antes. Con unas 30 personas en tu WhatsApp alcanza.'),
         ('¿Para quién no es?', 'Para quien recién empieza y todavía no tiene pacientes, ni para quien busca un curso para ver más adelante.'),
         ('¿Quién hace el trabajo?', 'Yo, contigo. Escribo tu página y tus mensajes, y el jueves 17 los enviamos juntos.')],
    cierre='Enero se vende <em style="color:var(--oro)">en diciembre.</em>',
    legal='Servicio de armado y acompañamiento en negocios para profesionales independientes de la salud.'))

arma(dict(
    ruta='programa-de-tu-centro', cal='tkpCZBdxgaSeP5Y4oJPr', sin_wa=True,
    titulo='El programa de tu centro',
    desc='En 20 minutos hacemos la cuenta con los números de tu centro y te llevas los 8 temas de tu programa. Para centros de salud y bienestar.',
    h1='Un ingreso mensual para tu centro <em>que no depende de los turnos.</em>',
    bajada='Para centros de salud y bienestar de 3 a 15 profesionales.',
    guia='En 20 minutos hacemos la cuenta con los números de tu centro y te llevas los 8 temas de tu programa. Te los quedas aunque no sigamos.',
    boton='Elegir horario',
    pasos_t='En la llamada · 20 minutos',
    pasos=['Me cuentas cómo funciona tu centro y qué atienden.','Te digo qué programa podría ofrecer tu centro con el equipo que ya tiene. Esa idea te la llevas igual.','Si te sirve, te cuento cómo lo armo yo y cuándo queda listo.'],
    micro='20 minutos conmigo · Sin costo · Con quien decide',
    fecha='Agenda abierta hasta el miércoles 16 de diciembre. El 18 me tomo unos días.',
    sub='Vemos cuánto puede dejar un grupo en tu centro, los 8 temas pensados para tus pacientes y qué haría falta de tu equipo: una hora por semana.',
    casos='Con quienes <em>ya trabajé.</em>',
    faq=[('¿Qué pasa en la llamada?', 'Son 20 minutos por videollamada. Hacemos la cuenta con los números de tu centro y te llevas los 8 temas del programa armados para tus pacientes. Si decides con un socio, súmalo.'),
         ('¿Qué es el programa?', 'Un grupo online con cuota mensual que el centro cobra directo. Sirve para las personas que hoy esperan turno o que ya terminaron su plan. Lo da un profesional de tu equipo.'),
         ('¿Qué tiene que hacer mi equipo?', 'Poner una hora por semana de un profesional. El programa, la página con el cobro, la app con la marca del centro y los mensajes para avisar los armo yo.'),
         ('¿Hay que prepararlo con tiempo?', 'No. Lo dejo listo en privado en 3 días. Lo revisan tranquilos y lo lanzan cuando quieran en enero.'),
         ('¿Reemplaza la atención individual?', 'No. Acompaña a quien espera turno o a quien ya terminó. No promete resultados clínicos.'),
         ('¿Cuánto cuesta?', 'Depende del tamaño del centro y del grupo. Te lo digo en la llamada, con los números de ustedes.')],
    cierre='Que cada ingreso de tu centro no dependa <em style="color:var(--oro)">de un turno.</em>',
    legal='Servicio de armado de programas grupales para centros de salud y bienestar.'))
