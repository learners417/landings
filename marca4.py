"""Letra del manual de marca v4 (20 dic 2026, TCD): títulos en Cal Sans, texto en Inter SemiBold.
«No se usa ninguna otra letra.» Se aplica al final de publicar.py sobre site/, menos las privadas de clientes."""
import re
PRIVADAS = re.compile(r'^(propuesta-|sharyl|arelis|ani-|kensho|la-decision|mapa-kensho|retiros|anfitriones|calculadora|index$)')
TITULO = r"(?:Fraunces|Cormorant Garamond|Playfair Display|Sofia Sans Condensed|Anton)"
TEXTO = r"(?:Literata|Lora|Spectral|Manrope|Poppins|Sora|Plus Jakarta Sans|Figtree|Inter)"
ENLACE = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
          '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cal+Sans&family=Inter:ital,wght@0,400;0,600;0,700;0,800;1,600&display=swap">')
CSS = """<style id="marca4">
html{font-synthesis:none}
body{font-family:Inter,system-ui,sans-serif;font-weight:600}
h1,h2,h3{font-family:'Cal Sans',Inter,system-ui,sans-serif!important;font-weight:400!important;letter-spacing:0!important;word-spacing:.12em}
h1 em,h2 em,h3 em,h1 i,h2 i,h3 i{font-style:normal!important}
b,strong{font-weight:800}
</style>"""
def marca4(s):
    s = re.sub(r'<link[^>]+fonts\.googleapis\.com/css2[^>]*>\s*', '', s)
    s = re.sub(r'<link[^>]+rel="preconnect"[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*', '', s)
    s = re.sub(r"@import\s+url\([^)]*fonts\.googleapis[^)]*\);?", '', s)
    s = re.sub(r"""(['"]?)%s\1""" % TITULO, "'Cal Sans'", s)
    s = re.sub(r"""(?<![\w-])(['"]?)%s\1(?![\w-])""" % TEXTO, "Inter", s)
    s = re.sub(r'font-weight:\s*(?:300|400|500|normal)\b', 'font-weight:600', s)
    s = s.replace('</head>', ENLACE + '\n' + CSS + '\n</head>', 1)
    return s
def aplicar(site):
    n = 0
    for f in site.rglob('*.html'):
        ruta = str(f.relative_to(site))[:-5]
        if PRIVADAS.match(ruta): continue
        f.write_text(marca4(f.read_text())); n += 1
    return n
