"""Piel v19 en las dos landings del BSL (fijas/enero-cobrado.html y fijas/programa-de-tu-centro.html).
Uso: python3 v19_fijas.py  (pone o renueva el bloque <!--v19-->…<!--/v19--> antes de </head>; build/publicar copian fijas a site/)."""
import re
G=re.search(r'--grano19:(url\(".*?"\))',open('src/v19.css').read()).group(1)
CSS='''<!--v19--><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600..900&display=swap">
<style>/* Piel v19 (17 dic 2026): la estética de los libros y carruseles aprobada por TCD. Encima del estilo de la página. */
:root{--oro19:#E7C67E;--crema19:#EFE6D4;--grano19:GRANO}
body{background-color:var(--crema19)!important;background-image:var(--grano19)!important}
h1,h2{font-family:Fraunces,Georgia,serif!important;font-weight:800!important;letter-spacing:-.022em!important;line-height:1.06!important}
h1 em,h2 em{font-family:inherit!important;font-style:normal!important;font-weight:800!important;background:var(--oro19)!important;-webkit-background-clip:border-box!important;background-clip:border-box!important;-webkit-text-fill-color:#1F2A2E!important;color:#1F2A2E!important;padding:.02em .14em .07em;border-radius:3px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.hero{background:#1B3043 var(--grano19)!important}
.hero:before{display:none}
section{background-color:var(--crema19)!important;background-image:var(--grano19)!important}
section.regalo{background-color:#8E4530!important;color:#F5EDDC}
section.regalo h2,section.regalo .w>p,section.regalo .w>p *{color:#F5EDDC!important}
section.pruebas{background-color:#2F7A80!important;color:#F5EDDC}
section.pruebas *:not(.btn):not(svg):not(path){color:#F5EDDC!important}
section.pruebas hr,section.pruebas [class*=sep]{border-color:rgba(245,237,220,.3)!important}
section.javo{background-color:#2C4A37!important}
section.cierre{background-color:#1B3043!important;color:#F5EDDC}
section.cierre h2,section.cierre p{color:#F5EDDC}
.btn{background:var(--oro19)!important;color:#1F2A2E!important;border-radius:10px!important;font-weight:800}
.legal{background-color:#1B3043!important;background-image:var(--grano19)!important}
</style><!--/v19-->'''.replace('GRANO',G)
for f in ('fijas/enero-cobrado.html','fijas/programa-de-tu-centro.html'):
    s=open(f).read()
    s=re.sub(r'<!--v19-->.*?<!--/v19-->\n?','',s,flags=re.S)
    s=s.replace('</head>',CSS+'\n</head>',1)
    open(f,'w').write(s); print(f,len(s))
