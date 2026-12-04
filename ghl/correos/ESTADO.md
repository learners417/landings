# Correos del low ticket · diseño marca v3 · estado al 4 dic 2026

**Javo aprobó el diseño el 4 dic** sobre la hoja `E:\Dev\landings\_qa\hoja-correos.jpg`. Nada cargado en GHL. Nada publicado:
en `landings` no hay commit ni push de este trabajo (el repo es público).

## Hecho
- 13 correos con la plantilla nueva en `ghl/correos/html/`: `obra-entrega`, 7 `h-*`, 5 `e-*`. El diseño anterior está en
  el commit 405bd24.
- Texto, links y campos de GHL iguales a los anteriores (lo comprueba `armar.py` en cada armado). El marcador del link
  de Drive se conserva; el link real vive solo en GHL.
- Plantilla: `ghl/correos/plantilla-correo.html`. Armado: `python -X utf8 ghl/correos/armar.py`.
- Imágenes (JPG y PNG): `imgs/correo/`, con `python -X utf8 ghl/correos/imagenes.py`.
- Hoja: `node _qa/capturas-correo.mjs` y `python -X utf8 _qa/hoja-correo.py` (celular 390 px, claro y oscuro).

## Decisiones de diseño (cambiar en `armar.py`)
- El asunto va de título (Literata). Es lo único visible que se suma, junto con la firma «JAVO KATZ» al pie.
  El «Javo» de cada correo queda igual.
- Color por correo: lago (entrega, hora real, precios, impostor, comunidad, mastermind), montaña (5 mensajes,
  protocolo), río (checklist), Héroe (Clínica del Líder, trilogía), Libertades (materias, intangibles).
- El primer link es el botón; los demás quedan como link de texto.
- Se unen con espacio duro el número y su unidad y las dos últimas palabras de cada párrafo.
- Sin textura de grano en el fondo: con el modo oscuro de Gmail el texto puede quedar ilegible sobre una imagen.

## Falta
1. ~~El sí de Javo.~~ Hecho (4 dic).
2. **Antes de pegar en GHL:** commit y push de `imgs/correo/` y `ghl/correos/` a `main`. Sin eso las imágenes no
   cargan (las rutas son `cdn.jsdelivr.net/gh/learners417/landings@main/imgs/correo/…`).
3. **Probar un solo correo en GHL primero.** El editor de los flujos cambió la letra de los correos al guardar el 9 nov;
   no se sabe si respeta tablas, estilos y el bloque `<head>`. Ver en la vista de código y con un envío de prueba. Si lo
   rompe: crear cada correo como plantilla de código en Marketing → Correos y elegirla en la acción del flujo.
4. Pegar los 13, uno por uno, desde Chrome. En `obra-entrega`, reemplazar el marcador por el link de la carpeta que ya
   está en el correo actual de GHL (copiarlo antes de borrar el contenido).
5. Sin ver: Gmail, Apple Mail y Outlook reales. Las capturas son de Chrome; el modo oscuro automático de Gmail y el
   Outlook de escritorio no se pueden simular ahí.

## Visto por Javo al aprobar (sigue así)
- La entrega muestra las tapas nuevas, pero los PDF de la carpeta de Drive todavía tienen las viejas.
- Héroe descapado: se usa la tapa del tomo 1 (como en las páginas), y dice «Tomo 1 de 3».
- No se tocaron «Lectores · 10 días» (`d0` a `d9`) ni los correos de después del 97: siguen con el diseño anterior.
