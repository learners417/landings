# Correos del low ticket · diseño marca v3 · estado al 4 dic 2026

**Diseño aprobado por Javo el 4 dic** (hoja `E:\Dev\landings\_qa\hoja-correos.jpg`). Subido a `main` (commit 03de135).
**En GHL no cambió nada:** el editor de los flujos rompe el diseño y falta el sí de Javo para la otra vía.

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

## Probado en GHL el 4 dic (sin guardar nada)
- **«Redacción rápida» rompe el diseño** (probado con `h-phr`): borra `<head>`, `<style>`, el modo oscuro, las letras web
  y el código de Outlook; deja todo en negrita, links azules y el botón ilegible. Comparación:
  `E:\Dev\landings\_qa\comparacion-h-phr-ghl.png`. La acción se canceló y quedó como estaba.
- **Copia de los 13 cuerpos actuales:** `E:\Dev\respaldo-correos-ghl-2026-12-04\` (fuera del repo, link de Drive tapado).
- Texto y links de GHL iguales a los nuevos en 11. `obra-entrega`: solo el link de Drive (esperado).
- **`h-recursos` difiere:** GHL dice «las seis herramientas y mis avisos, en un solo lugar»; el nuevo dice «…el aula y el
  vivo de los jueves a las 19:00…». Preguntar a Javo antes de pegar (la vista previa en GHL aún dice «Los jueves a las
  19:00, en vivo»).
- **Imágenes: jsDelivr no es confiable para este repo.** Pesa más de 50 MB y a ratos responde 403
  («Package size exceeded»); pasó con 5 de las 13, en `@main` o por commit. GitHub directo respondió 13 de 13.
  Resolver el alojamiento antes de cargar nada (propuesta: biblioteca de medios de GHL).

## Falta
1. Sí de Javo a la vía de **plantilla de código** (Marketing → Correos, elegida en la acción con «Seleccione la
   plantilla existente»). Probar primero solo `h-phr`; la API de plantillas de GHL (clave del `.env`) puede servir, sin probar.
2. Alojar las imágenes en un lugar estable y cambiar la ruta en `armar.py`.
3. Decidir la frase de `h-recursos`.
4. Envío de prueba de `h-phr`: pedir antes el sí de Javo y la dirección.
5. Con su sí, los otros 12, uno por uno, sin tocar asunto, remitente ni lógica. En `obra-entrega` el link de Drive se
   toma del correo actual de GHL y nunca se escribe en el repo ni en archivos.
6. Sin ver: Gmail, Apple Mail y Outlook reales.

## Cómo se copia el código en el constructor
Abrir el correo, agrandar el panel, bajar, botón `</>`, `ctrl+a`, `ctrl+c`, cerrar con «Cancelar» (los dos). Cada flujo
tarda 2 a 3 minutos en cargar.

## Visto por Javo al aprobar (sigue así)
- La entrega muestra las tapas nuevas, pero los PDF de la carpeta de Drive todavía tienen las viejas.
- Héroe descapado: se usa la tapa del tomo 1 (como en las páginas), y dice «Tomo 1 de 3».
- No se tocaron «Lectores · 10 días» (`d0` a `d9`) ni los correos de después del 97: siguen con el diseño anterior.
