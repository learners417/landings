"""Copia a site/ solo las páginas de la piel orgánica (las de ORG en build.py), con su ruta de GHL.
No borra nada: en Windows publicar.py borra site/ entera y falla. La agenda y la preparación (fijas/) no pasan por aquí.
Uso: python -X utf8 build.py && python -X utf8 publicar_org.py"""
import re, io, shutil, pathlib
ECO = pathlib.Path(__file__).resolve().parent
bloque = re.search(r'^ORG=\{(.*?)\}', io.open(ECO / 'build.py', encoding='utf-8').read(), flags=re.S | re.M).group(1)
paginas = re.findall(r"'([a-z0-9-]+)'\s*:", bloque)
RUTA = {'recursos': ['recursos-gratuitos', 'para-empezar'], 'gracias': ['gracias']}
n = 0
for p in paginas:
    rutas = RUTA.get(p) or [('libro/' + p[6:]) if p.startswith('libro-') else p]
    for r in rutas:
        destino = ECO / 'site' / (r + '.html')
        assert destino.exists(), 'no existe en site/: ' + r   # una página nueva se publica con su paso en GHL, no por aquí
        shutil.copyfile(ECO / 'dist' / (p + '.html'), destino); n += 1
print(n, 'archivos de site/ actualizados ·', len(paginas), 'páginas orgánicas')
