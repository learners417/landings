import os,re,base64,json,pathlib,sys
# Las imágenes viven en este repo. La ruta salía clavada a mano
# (/home/claude/eco/imgs/) y el `if os.path.exists` de abajo hacía que, clonado
# en cualquier otra carpeta, el build se armara igual y SIN NINGUNA IMAGEN:
# 34 páginas publicadas con las tapas vacías y ningún error. Ahora la ruta sale
# del repo, y lo que falte se avisa en pantalla y corta el build.
I=os.path.join(os.path.dirname(os.path.abspath(__file__)),'imgs')+os.sep
FALTAN=[]
def imgs(s):
    # las imágenes van dentro de la página: data-img (las <img>) y data-tapa (los lomos del estante)
    ks=sorted(set(re.findall(r'data-(?:img|tapa)="([^"]+)"',s)))
    for k in ks:
        if not os.path.exists(I+k) and k not in FALTAN: FALTAN.append(k)
    # 20 dic 2026: las imágenes ya no van dentro de la página (llegaban a 461 KB de 604 en /lo-que-el-sur-te-ensena).
    # Van por jsDelivr y base.js las pide al acercarse (loading=lazy); si jsDelivr falla, cae a GitHub.
    m={k:'https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/'+k for k in ks if os.path.exists(I+k)}
    return '<script>window.TCD_IMGS='+json.dumps(m)+';</script>'
css=open('src/base.css').read(); cfg=open('src/config.js').read(); js=open('src/base.js').read(); cla=open('src/clarity.js').read()
ecss=open('src/edicion.css').read(); ejs=open('src/edicion.js').read(); estante=open('src/estante.html').read()
pcss=open('src/paisaje.css').read(); vcss=open('src/vivo.css').read(); vjs=open('src/vivo.js').read(); pjs=open('src/paisaje.js').read()   # la piel Paisaje (14 nov 2026)
ocss=open('src/organico.css').read(); ojs=open('src/organico.js').read()
v19css=open('src/v19.css').read(); v19js=open('src/v19.js').read()   # la piel v19 (17 dic 2026): la estética de los libros y carruseles, encima de la orgánica   # la piel orgánica de los libros (dic 2026): solo las páginas que la piden
# Qué páginas llevan la piel orgánica y qué dibujo va en su portadilla ('' = sin dibujo). Una página que no está aquí no cambia.
# Fuera a propósito: la agenda y la preparación (fijas/, campaña activa), /clase y /gracias-clase, y las redirecciones.
ORG={'libros':'','gracias':'','capitulos':'libros','lo-que-el-sur-te-ensena':'ranasello','heroe-descapado':'heroe',
     'capitulo-lago':'rana','capitulo-montana':'montana','capitulo-viento':'condor','capitulo-rio':'rio','capitulo-bosque':'araucaria',
     'capitulo-sanadores':'refugio','capitulo-heroe':'heroe','capitulo-libertades':'capas',
     'camino':'brujula','libro-lago':'rana','libro-montana':'montana','libro-viento':'condor','libro-rio':'rio','libro-bosque':'araucaria',
     'libro-umbral':'refugio','libro-audio':'mate','materias-pendientes':'','intangibles':'',
     # marca Tu Clínica Digital (tcd:): grano, hilo, dibujo y cierre de noche, con sus títulos en Manrope
     'inicio':'tcd:','recursos':'tcd:fogon','herramienta':'tcd:','phr':'tcd:brujula','impostor':'tcd:brujula','guiadeprecios':'tcd:brujula',
     'generador-caja':'tcd:brujula','creatuprotocolo':'tcd:brujula','automatizar':'tcd:brujula','la-cima':'tcd:refugio','mastermind':'tcd:cumbre',
     'clinica-del-lider':'tcd:','prensa':'tcd:','privacidad':'tcd:','terminos':'tcd:',
     # 20 dic 2026: las páginas que faltaban (enlace del perfil de cada cuenta, la comunidad, los casos)
     'regalo':'tcd:','regalo-libres':'','comunidad':'tcd:fogon','casos':'tcd:','javo':'tcd:'}
def organico(s,med):
    # la clase va primero: la piel nombra <body class="organico"> en sus comentarios y la búsqueda la encontraría antes que al body
    cl='organico tcd' if med.startswith('tcd:') else 'organico'; med=med[4:] if med.startswith('tcd:') else med
    b=re.search(r'<body[^>]*>',s).group(0)
    if 'organico' not in b:
        s=s.replace(b,(b.replace('class="','class="'+cl+' ',1) if 'class="' in b else b.replace('<body','<body class="'+cl+'"',1)),1)
    if '/*ORGANICO_CSS*/' in s:
        s=s.replace('<style>/*ORGANICO_CSS*/</style>','<style>\n'+ocss+'\n</style>',1).replace('<script>/*ORGANICO_JS*/</script>','<script>\n'+ojs+'\n</script>',1)
    else:
        s=s.replace('</head>','<style>\n'+ocss+'\n</style>\n</head>',1)
        s=s[:s.rindex('</body>')]+'<script>\n'+ojs+'\n</script>\n'+s[s.rindex('</body>'):]
    img=lambda n:'<img class="medallon" data-org="imgs/organico/%s.webp" alt="" width="480" height="480">'%n
    if med: s=re.sub(r'(<section class="portadilla"[^>]*>\s*<div class="wrap">\s*<div class="pliego">\s*<div class="recto">)',lambda m:m.group(1)+'\n    '+img(med),s,count=1)
    s=re.sub(r'(<footer class="colofon"[^>]*>\s*<div class="wrap">)',lambda m:m.group(1)+'\n  '+img('noche').replace('>',' loading="lazy">'),s,count=1)
    return s
def v19(s):
    # la piel v19 va encima de todo, en las mismas páginas que la orgánica: clase en el body, Fraunces, su estilo y su guion
    i=s.index('</head>'); m=re.compile(r'<body[^>]*>').search(s,i); b=m.group(0)   # el body de verdad: el que sigue a </head> (los estilos nombran <body class=...> en sus comentarios)
    s=s[:m.start()]+(b.replace('class="','class="v19 ',1) if 'class="' in b else b.replace('<body','<body class="v19"',1))+s[m.end():]
    s=s.replace('<html lang="es"','<html lang="es" translate="no"',1)   # Chrome en el celular «traducía» español a español (consultante → consultor, EE. UU. UU.)
    s=s.replace('</head>','<meta name="google" content="notranslate">\n</head>',1)
    s=s.replace('</head>','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600..900&display=swap">\n<style>\n'+v19css+'\n</style>\n</head>',1)
    return s[:s.rindex('</body>')]+'<script>\n'+v19js+'\n</script>\n'+s[s.rindex('</body>'):]
cabeza='<script>\n'+cfg+'\n</script>\n<script>\n'+cla+'\n</script>'
# Paisaje vivo sobre la Edición (16 nov 2026): lo que se mira pasa a Manrope y las versalitas a letra normal.
# Cormorant queda solo para lo que se cita (frases, poemas, dedicatorias, la firma).
CITA=re.compile(r'blockquote|cita|epigrafe|poema|dedi|firma|frase')
def a_paisaje(c):
    def regla(m):
        sel,cuerpo=m.group(1),m.group(2)
        if sel.strip().startswith('@') or ':root' in sel: return m.group(0)
        tit=('var(--f-titulo)' in cuerpo) or ('Cormorant' in cuerpo and 'font-family' in cuerpo)
        if tit:
            if CITA.search(sel):
                cuerpo=cuerpo.replace('var(--f-titulo)','var(--f-cita)')
            else:
                cuerpo=re.sub(r'font-family:[^;}]*','font-family:var(--vista)',cuerpo)
                cuerpo=cuerpo.replace('font-style:italic','font-style:normal')
                cuerpo=re.sub(r'font-weight:(?:400|500|600)\b','font-weight:700',cuerpo)
                if 'font-weight' not in cuerpo: cuerpo+=';font-weight:700'
                if 'letter-spacing' not in cuerpo: cuerpo+=';letter-spacing:-.02em'
        if 'uppercase' in cuerpo and not CITA.search(sel):
            cuerpo=cuerpo.replace('text-transform:uppercase','text-transform:none')
            cuerpo=re.sub(r'letter-spacing:\s*\.?\d*\.?\d+em','letter-spacing:0',cuerpo)
            cuerpo=re.sub(r'font-family:[^;}]*','font-family:var(--vista)',cuerpo)
            if 'font-family' not in cuerpo: cuerpo+=';font-family:var(--vista)'
            cuerpo=re.sub(r'font-weight:(?:400|500|600)\b','font-weight:700',cuerpo)
            if 'font-weight' not in cuerpo: cuerpo+=';font-weight:700'
        if not CITA.search(sel):
            # en Paisaje la letra no se espacia: sin versalitas no hace falta aire entre letras
            cuerpo=re.sub(r'letter-spacing:\s*\.(?:0[5-9]|[1-9])\d*em','letter-spacing:0',cuerpo)
        if re.search(r'\bbtn\b',sel):
            # los botones son redondos y sin el doble filete de la Edición
            cuerpo=re.sub(r'box-shadow:\s*inset[^;}]*','box-shadow:none'+(' !important' if 'box-shadow' in cuerpo and '!important' in cuerpo.split('box-shadow',1)[1].split(';',1)[0] else ''),cuerpo)
            cuerpo=re.sub(r'border-radius:\s*\d+px','border-radius:999px',cuerpo)
        return sel+'{'+cuerpo+'}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}',regla,c)
os.makedirs('dist',exist_ok=True)
for f in sorted(p.stem for p in pathlib.Path('pages').glob('*.html')):
    s=open('pages/%s.html'%f).read()
    s=s.replace('<!--ESTANTE-->',estante)
    # el embudo de centros (dic 2026): estilo y guion propios, sin píxel ni Clarity todavía
    if '/*CENTROS_CSS*/' in s:
        s=s.replace('<style>/*CENTROS_CSS*/</style>','<style>\n'+open('src/centros.css').read()+'\n</style>',1).replace('<script>/*CENTROS_JS*/</script>','<script>\n'+open('src/centros.js').read()+'\n</script>',1)
    if f in ORG: s=re.sub(r'(data-(?:img|tapa|repo)="(?:imgs/)?)tapas/',r'\1tapas5/',s)   # las tapas pintadas (17 dic 2026, tapas5; héroe sigue la de tapas4), con los mismos nombres y tamaños
    if f in ORG: s=s.replace('imgs/app/','imgs/app3/')   # capturas de la app nueva (17 dic 2026, hechas con capturas-app/)
    # el precio en los botones: en el celular baja a su propia línea («Quiero Tu nuevo precio» / «97 USD»), nunca se parte
    if f!='gracias': s=re.sub(r' · <span data-precio="(\w+)">(\d+)</span> USD',r'<span class="pr"><span class="sep"> · </span><span data-precio="\1">\2</span>&nbsp;USD</span>',s)
    if '/*PAISAJE_CSS*/' in s:   # la piel Paisaje de Tu Clínica Digital (14 nov 2026): las imágenes van por jsDelivr, no dentro de la página
        s=s.replace('<style>/*PAISAJE_CSS*/</style>','<style>\n'+pcss+'\n</style>\n'+cabeza,1)
        s=s.replace('<script>/*PAISAJE_JS*/</script>','<script>\n'+js+'\n</script>\n<script>\n'+pjs+'\n</script>',1)
        for k in re.findall(r'data-repo="([^"]+)"',s):
            if not os.path.exists(os.path.join(os.path.dirname(I.rstrip(os.sep)),k)) and k not in FALTAN: FALTAN.append(k)
    elif '/*EDICION_CSS*/' in s:   # la Edición Libres (9 nov 2026) vestida de Paisaje vivo (16 nov 2026)
        s=s.replace('<style>/*EDICION_CSS*/</style>','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400..800&display=swap">\n<style>\n'+ecss+'\n'+vcss+'\n</style>\n'+cabeza,1)
        if f not in ('clinica-del-lider','javo'):   # La Clínica del Líder es otra marca y /javo es la página personal: conservan «Javo Katz»
            s=re.sub(r'(<a class="marca"[^>]*>)\s*Javo Katz\s*</a>', r'\1<span class="lomos" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>Tu Clínica Digital</a>', s)
        s=s.replace('Compuesto en Cormorant Garamond y Literata.','Compuesto en Manrope y Literata.')
        s=re.sub(r'<style>(.*?)</style>', lambda m: '<style>'+a_paisaje(m.group(1))+'</style>', s, flags=re.S)
        s=s.replace('<script>/*EDICION_JS*/</script>',imgs(s)+'\n<script>\n'+js+'\n</script>\n<script>\n'+ejs+'\n</script>\n<script>\n'+vjs+'\n</script>',1)
    else:
        s=s.replace('<style>/*BASE_CSS*/</style>','<style>\n'+css+'\n</style>\n'+cabeza,1)
        s=s.replace('<script>/*BASE_JS*/</script>',imgs(s)+'\n<script>\n'+js+'\n</script>',1)
    if f in ORG: s=organico(s,ORG[f]); s=v19(s)
    if 'cdn.jsdelivr.net/gh/' in s and 'rel="preconnect" href="https://cdn.jsdelivr.net"' not in s:   # 20 dic 2026: las imágenes vienen de jsDelivr
        s=s.replace('</head>','<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>\n</head>',1)
    assert '/*ORGANICO' not in s and '/*BASE' not in s and '/*EDICION' not in s and '/*PAISAJE' not in s, f
    open('dist/%s.html'%f,'w').write(s)
    print(f, len(s))

# Una imagen que falta no se publica en silencio: el build corta acá.
if FALTAN:
    print('\nFALTAN %d imagen(es) en %s:' % (len(FALTAN), I))
    for k in FALTAN: print('  ·', k)
    sys.exit(1)
