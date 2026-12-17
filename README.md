# Las landings de Javo Katz · Tu Clínica Digital

Aquí se guarda y se arma el código de las páginas. Las páginas viven en GHL (tuclinica.digital/ruta),
con sus calendarios, formularios, estadísticas y automatizaciones.

## Cómo llega cada página a GHL
Cada página de GHL tiene un solo bloque «Código personalizado» con una línea: `ghl-linea.html`.
Es la misma línea en todas. Esa línea trae `cargador.js`, y el cargador trae `site/<ruta>.html`
(la ruta de GHL decide el archivo: `/impostor` → `site/impostor.html`) y la monta dentro de la
página de GHL. GHL sigue haciendo lo suyo por detrás: estadísticas del embudo, atribución,
formularios y calendarios.

- Fuente principal: jsDelivr (`cdn.jsdelivr.net/gh/learners417/landings@main/...`). Respaldo: GitHub.
- La página se ve igual que sola: el cargador apaga los estilos de GHL y corre los scripts en orden.
- El píxel de TCD recibe sus eventos solo (`trackSingle`), aunque GHL tenga otro píxel en la página.
- Seguro de dominio (4 dic 2026): el cargador solo monta una página que lleva el píxel de TCD si el dominio es
  tuclinica.digital. En el dominio de otra marca (ropaez.com, experienciaspatagonicas.com) muestra el aviso neutro
  «La página se está actualizando», sin página ni píxel de TCD. Las páginas de Roberto, EP, Ani y los planes no llevan
  ese píxel y cargan en cualquier dominio. La raíz de un dominio ajeno se define en `RAIZ` (ropaez.com → kensho).
  Origen: del 1 al 3 dic 2026 la raíz de ropaez.com mostró el inicio de TCD a los anuncios de Roberto.

## Cómo se corrige y se sube
1. Se edita la fuente: `pages/*.html` (las páginas), `src/` (la piel común y `config.js`:
   rutas, precios, links de pago, WhatsApp, píxel), `fijas/` (la agenda y la preparación).
2. Se arma: `python3 build.py && python3 publicar.py` (de `pages/` a `dist/`, y todo a `site/`).
3. Se revisa: `python3 chico.py 390 dist/*.html` (errores y letra menor a 16 px).
4. Push a `main` y se purga jsDelivr de cada archivo que cambió:
   `https://purge.jsdelivr.net/gh/learners417/landings@main/site/<ruta>.html`.
   En un minuto está en vivo. GHL no se toca.

## Una página nueva
1. `pages/<ruta>.html` → armar → push → purga.
2. En GHL: se clona un paso que ya tenga la línea y se le pone la ruta exacta. Título y descripción
   en la configuración SEO del paso (es lo que muestran WhatsApp y Facebook al compartir).

Las meditaciones van con barra: `pages/libro-<x>.html` sale en `site/libro/<x>.html` y GHL la sirve en `/libro/<x>`.
Una misma página con dos rutas: `TAMBIEN` en publicar.py (recursos.html sale como /recursos-gratuitos y /para-empezar).

La lista de espera: formulario de GHL «Lista de espera» `YX3xdi92MbG4VuM15vPk` (nombre, correo y el campo oculto
`contact.lista_de_espera`, clave de consulta `lista`). Cada botón `data-espera="<lista>"` lo abre con su lista puesta.

La puerta de las seis herramientas (8 nov 2026): formulario de GHL «Herramientas · para empezar» `0RGhK8342PTwkXk0MsCa`
(nombre, correo y el campo oculto `contact.herramienta`, clave de consulta `herramienta`, con contacto fijo).
En /phr, /guiadeprecios, /impostor, /creatuprotocolo, /generador-caja y /automatizar, cada botón a la comunidad lo abre
con la ruta de la página puesta y, al enviarlo, abre la herramienta (`TCD.herramientas`; desde el 15 nov 2026, antes iba a Skool).
Cuatro herramientas viven en `/herramienta?h=<ruta>` (pages/herramienta.html: precio, 5 mensajes, protocolo y los 12 procesos);
hora real y Neuro-Escáner, en su página de GHL. La comunidad (`TCD.comunidad`) es «Sanadores Libres», en Comunidades de GHL.
Quien ya dejó su correo en ese navegador entra directo. En GHL, el flujo publicado «Herramientas · etiqueta» suma
`herramientas`, `carta-semanal` y `herramienta-<ruta>` (etiqueta dinámica con el campo). No entra a «Lectores · 10 días»:
su correo 1 dice «Tu capítulo está abierto».

Los tres formularios (herramientas, lista de espera y la puerta de los capítulos) van en un iframe simple, sin
`form_embed.js`: ese script los escondía desde la segunda visita. La dirección lleva el dato oculto y las UTM de la página.
El envío se detecta con el mensaje `set-sticky-contacts` de GHL; por eso el formulario de las herramientas y el de la
puerta de los capítulos (`s3o93G3fWK3VrO6Gin1n`) tienen «Contacto fijo» encendido. Sin probar todavía con un envío real.

Si un paso de GHL tiene otra ruta pero debe mostrar una página existente, va una línea antes:
`<script>window.TCD_PAGINA='el-numero'</script>` (así está `/el-numero-2245`).

## La agenda (/instala-tu-clinica) y la preparación (/preparacion-h) · con la línea desde el 16 nov 2026
Hasta el 16 nov 2026 su bloque de GHL tenía la página entera pegada (cargaba más rápido, pero cada cambio había que pegarlo a mano).
Desde el 16 nov (decisión de Javo) usan la línea como las demás: GHL ya no se toca para cambiarlas.
- /instala-tu-clinica: paso «VSL HIGH», solo `ghl-linea.html`. Sirve `site/instala-tu-clinica.html`.
- /preparacion-h: paso «Preparación», `<script>window.TCD_PAGINA='preparacion'</script>` y después `ghl-linea.html`. Sirve `site/preparacion.html`.
Para cambiarlas: se edita `fijas/agenda.html` o `fijas/preparacion.html`, `python3 build.py; python3 publicar.py` (las copia a `site/`), y se sube a main.
Ojo: estas dos traen el píxel adentro de la página. Abrirlas, también con `?rama=`, dispara PageView y ViewContent:
se revisan con una prueba local (red bloqueada), no en el navegador.
Con la línea, GHL ya no sirve las etiquetas de la página: el título, la descripción y la imagen que ven Google y WhatsApp
salen del panel SEO de cada paso en el editor de GHL (cargados el 17 nov: los mismos de la página; /preparacion-h con `robots: noindex`).
Si cambia el título o la descripción de la página, hay que cambiarlos también ahí.

## Anfitriones del Sur (/anfitriones) · la marca de Ailu
Vive en `experienciaspatagonicas.com/anfitriones` (subcuenta de GHL «Experiencias Patagónicas» `Z2vTNR3p0cXAApYeIzF5`).
Es `fijas/anfitriones.html`: sin la piel de TCD y sin su píxel; lleva el píxel de Experiencias Patagónicas `2031253547512073`.
En GHL el paso tiene la misma línea de siempre (`ghl-linea.html`). El calendario de 15 minutos con Ailu va en `data-cal` del bloque `#cal`.


## Experiencias Patagónicas (/retiros-2027) · retiros 2027
Es `fijas/retiros.html` (copia en `site/retiros.html`): misma familia visual que /anfitriones, píxel de Experiencias Patagónicas `2031253547512073`.
Las 7 fechas de 2027, el retiro de ejemplo (al organizador le queda el 51 %), el honorario del 12 % desde USD 1.800 y la agenda de 30 minutos con Ailu.
La agenda es el calendario «Tu evento en la Patagonia» de GHL, por su URL personalizada `agendasretiro` (`data-cal` acepta el id o el slug).
Vive en GHL en el paso «RETIROS 2027» (/retiros-2027) del embudo de Experiencias Patagónicas, con la línea del cargador y `window.TCD_PAGINA='retiros'`. La /retiros nativa con el video de Ailu sigue intacta. La agenda es el calendario «Experiencias Patagónicas · 30 minutos con Ailu» (`ep-retiros-ailu`), conectado a EP-2 y EP-3.

## Experiencias Patagónicas y Anfitriones del Sur · piel «Lago» (16 nov 2026)
Las dos páginas de Ailu se escriben en `ep/` y se arman con `python3 ep/build.py`, que deja cada una entera en
`fijas/` y `site/`. La piel es una sola (`ep/ep.css` + `ep/ep.js`): Fraunces y Manrope, fotos de Unsplash con la misma luz,
película de portada, calculadora, fechas, agenda de GHL y la barra fija del celular. Las fotos van como `U(photo-id,ancho)`.
Revisión local sin red: `python3 ep/qa.py site/retiros.html site/anfitriones.html` (capturas en /tmp/qa, letra chica y desbordes).
Vista previa de una rama: `experienciaspatagonicas.com/retiros-2027?rama=<rama>`.

## Dónde está cada página en GHL
Ubicación `SImzaMApYvtVV8UzvlgD`. Para abrir un paso:
`app.gohighlevel.com/v2/location/SImzaMApYvtVV8UzvlgD/funnels-websites/funnels/<embudo>/steps/<paso>/overview`

| Embudo | Ruta · paso |
|---|---|
| Lead Magnets CLINICA `k1NEUGyFTYaAoKUtWT7w` | phr `04a1dad1-1aeb-427f-8ce6-0bb9806cdcdb` · generador-caja `8eee0214-ed86-4b1a-b43a-a80eb003fc48` · automatizar `9546be7b-0d30-472a-9e94-e55aa00418d4` · creatuprotocolo `fad23d63-4d3f-4a19-82f7-23badba14bfc` · modelodenegocio `c777a39b-8f8a-4692-9262-5fc6674bb2e5` · guiadeprecios `f431f050-b031-4ca0-b7e5-ce49d658188d` · impostor `1ee2dadf-7755-4b2e-b2aa-96e23b7f9679` · herramienta `0ee9b0fe-6c4f-432e-8ca8-f251f5ff4f57` (9 nov, clon de phr: el link de los correos) |
| Embudo VSL `K6tkjbXeKGJeq5QCdK6e` | recursos-gratuitos `0ce926ec-3813-4aa1-81ec-187cbafbeb66` · app-745191 `0454424a-dc52-4e05-a519-f936bc7e9d21` · generador-pp `ae874638-3a08-41c7-9da6-1661b4e6c75d` (la línea desde el 17 nov 2026: `site/generador-pp.html` lleva a /herramienta?h=plan con sus parámetros; título, descripción e imagen en el panel SEO) · portada `/` paso home `107804f6-095f-468c-ad18-4d38adf02847` (la línea con `TCD_PAGINA='inicio'`, desde el 8 nov 2026) · instala-tu-clinica paso «VSL HIGH» `fcb49aa2-5ffa-4d64-8d7a-f02774e4461d` (la línea, desde el 16 nov 2026) · preparacion-h paso «Preparación» `2a82a728-9708-4b9d-b369-146dbcec9efa` (`TCD_PAGINA='preparacion'` + la línea) · privacidad paso «Privacidad» `95332b95-919f-4ede-9c47-0b0c8d8b4e69` y terminos paso «Términos» `666962b7-5903-460f-8fdd-13afb4af32f5` (la línea, desde el 16 nov 2026; clonados de recursos-gratuitos, con su título y descripción propios en el panel SEO del editor desde el 17 nov) |
| Subir tus Precios `TFFgX8uSCcOGdx9B6Ssv` | el-numero `38121e9f-773e-47ee-8681-392800566c68` · checkout `85b82fce-6f00-4fec-99da-cf9f34d9f571` (formulario de pedido de GHL) |
| Libros y App `eQrRazCor9k0I4bsqIXc` | libros `1dc9a7d2-b2c8-4315-afd2-4d41dee290bd` · el-numero-2245 `fd8a7ed6-c15b-4f52-b5d7-7ab9d1239439` · gracias `888ce415-3d95-4d84-af14-5c1cff8aee51` · inicio `d41fdeaf-2684-4895-b89b-583bd81cf7a1` · app `f1facb03-a0a0-42bf-8dd0-28847c3e9090` · capitulos `5385d83c-8773-4e91-8d3e-65c93e484114` · capitulo-sanadores `7aa1a856-17e6-4a3e-959a-dcab08e6ec97` · capitulo-lago `ac8818b5-79cd-4ba1-bc48-f781e3ac69a4` · capitulo-montana `fca7d210-af67-4430-b149-f513c3ea3e82` · capitulo-viento `61fb8092-c937-48f4-9850-25c17776910d` · capitulo-rio `dbfb2896-64d9-44cc-bb89-67c89a7b051e` · capitulo-bosque `3a3c0b4a-d278-4811-85e4-3ef22667df43` · capitulo-heroe `449ae758-1222-4e0a-a7f0-06be9759af7c` · capitulo-libertades `c66fe98d-d68f-42d5-a0b7-fb2f459c262d` · lo-que-el-sur-te-ensena `232ab4b0-9cad-47ad-923f-7275dc5e6e6b` · heroe-descapado `35b9c5d3-e9ea-453f-98ca-c3b73f7d7a83` · materias-pendientes `fdae5089-6820-49f8-be33-f12f40642dc2` · intangibles `adf1be94-f4fe-4e1d-ac97-7c50c6726fcd` · clinica-del-lider `804f0033-9f85-446e-a72f-81b481c7f4c9` · camino `e06b0cea-5cd5-4735-903d-2f12e471f77a` · la-cima `5262a570-a55f-4bef-85be-b0846372f121` · mastermind `f08c3674-289f-4822-a709-19617dfd0db7` · para-empezar `784dfbaf-ce61-4aae-b5b6-b219813942d3` · prensa `e520afcd-a93e-409a-974f-20c1a9cc784d` · libro/umbral `e0362c99-4d2a-4cb5-900c-1667028486e5` · libro/audio `e404337b-2c3e-4e60-ab78-5986373bc84c` · libro/lago `c9dbf653-2700-4456-b77b-ee89d8a24f16` · libro/montana `a23de7c3-b40f-415c-91c7-61a173d9d1e9` · libro/viento `312900be-c7bc-4ebd-b3f2-c1bd4c07104a` · libro/rio `7dd0a5b0-557c-4c98-b109-b9cf1d37b9c7` · libro/bosque `7fc58030-4d68-4178-bf53-bce1eeee1674` (los 12 del 8 nov 2026) |

## Imagen al compartir (17 nov 2026, aprobada por Javo)
Google, WhatsApp e Instagram no corren el cargador: leen solo el panel SEO de GHL (título, descripción e imagen).
Cada página pública tiene su tarjeta de 1200 × 630 en `imgs/og/<clave>.jpg`: la marca de cinco lomos, la frase de la
página y su objeto (la app, las tapas o el medallón), con el manual de marca v3 (aprobado por Javo
el 4 dic 2026; las tarjetas con tapa van sin medallón). Se arman con `python -X utf8 og/tarjeta.py` (usa el Chrome sin ventana de la máquina
y Google Fonts; no se instala nada). `preparacion` no sale salvo que se pida por su nombre. Su URL va en el panel SEO del paso, en Imágenes:
`https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/og/<clave>.jpg`. /instala-tu-clinica conserva su foto.
En vivo desde el 17 nov 2026 (revisado página por página): 39 rutas con su tarjeta, una sola `og:image` cada una.
/modelodenegocio usa la de guiadeprecios, /recursos-gratuitos la de para-empezar, /preparacion-h la de preparacion y
/generador-pp la de herramienta. Sin tarjeta propia: /instala-tu-clinica (su foto), /privacidad, /terminos y /gracias.

## Páginas viejas de GHL (17 nov 2026, decidido por Javo)
33 páginas viejas que seguían abiertas en tuclinica.digital (las herramientas de antes, /libro-sanadores-libres, /clase-,
/10ken90, /bienvenida…) llevan a su versión nueva con un bloque al final del código de seguimiento del Head de su embudo
(Lead Magnets CLINICA y Embudo VSL). Copia exacta y mapa: `ghl/viejas.html`. Las de clientes, los manuales, el folleto y
los contratos siguen como están. En vivo desde el 17 nov 2026: los dos bloques están guardados en GHL (el del Embudo VSL
debajo del de /app-745191 y del de Clarity, que siguen igual) y /tasador-ip ya lleva a /herramienta?h=guiadeprecios
con sus parámetros. GHL pone el código del Head al hidratar la página: en el HTML del servidor aparece dentro del estado
de Nuxt, no como `<script>` del `<head>`.

## Qué hay en cada carpeta
- `pages/` · las páginas · `src/` · base.css, base.js, config.js · `imgs/` · tapas e imágenes (van dentro de cada página) · `imgs/og/` · las tarjetas para compartir · `og/` · cómo se arman
- `fijas/` · agenda y preparación (`piel-generador.html` queda sin uso desde el 17 nov 2026: /generador-pp es la línea)
- `tools.py` · arma las 6 páginas de herramientas · `port_capitulos.py` · arma los capítulos
- `cargador.js` y `ghl-linea.html` · cómo llegan las páginas a GHL
- `panel.py` · el panel de montaje manual (respaldo) · `site/` · lo que sirve el cargador (no se edita a mano)
- `ghl/retirado/` · copias de parches que vivían en el código de seguimiento de un embudo y ya pasaron a las páginas
  (el de Libros y App v3.2 salió de GHL el 6 nov 2026; los cambios de página se hacen aquí, no con parches)

## La Edición Libres (9 nov 2026, aprobada y en vivo)
Cada página es un libro de la colección: portadilla, índice, capítulos y colofón. Las páginas nuevas piden
`<style>/*EDICION_CSS*/</style>` y `<script>/*EDICION_JS*/</script>` (build.py pone `src/edicion.css`, `config.js`,
`clarity.js`, `base.js` y `src/edicion.js`). Desde el 9 nov **todas** las páginas están en la Edición, menos `/gracias`
(lógica del otro chat, sigue con `/*BASE_CSS*/` y el puente de `base.css`). Detalle del diseño: `EDICION.md`.
- La fuente de cada página es su archivo en `pages/`: todo cambio se hace ahí, a mano, y después se arma. Los generadores
  de la migración (`camino_ed.py`, `sur_ed.py`, `cdl_ed.py`, `proximos_ed.py`, `medita_ed.py`) vivían fuera del repo y
  quedaron atrás de `pages/` desde el 9 nov (las estaciones 1-7 · 8-14 · 15-35 · 36-84 · 85-90 se corrigieron en `pages/`):
  no se vuelven a correr.
- `/el-numero`, `/app` y `/app-745191` son redirecciones (El Número y la app suelta se retiraron: llevan a Tu nuevo precio).
- El precio en los botones (`… · <span data-precio>97</span> USD`): build.py lo envuelve en `.pr` para que en el celular
  baje entero a su propia línea («Quiero Tu nuevo precio» / «97 USD»).
- El estante de los 8 libros es uno solo: `src/estante.html`, puesto donde la página dice `<!--ESTANTE-->`.
- Las 6 herramientas salen de `tools.py` (con su palabra, su estación y su libro): `python3 tools.py` y después armar.
- Vista previa antes de publicar: subir a la rama `edicion` y abrir `tuclinica.digital/<ruta>?rama=edicion`
  (el cargador trae esa rama; sin píxel ni Clarity). Purgar `@edicion` en jsDelivr como `@main`.
- Los correos de entrega de las herramientas y de la lista de espera: `ghl/correos/herramientas-y-espera.md`.
  Su link es `/herramienta?h=<ruta>` (`pages/herramienta.html` + `TCD.herramientas` en config.js), con su paso en GHL desde el 9 nov.
  Los 12 correos están en GHL, en dos flujos publicados el 9 nov: «Herramientas · entrega» y «Lista de espera · primer correo».
- Tu nuevo precio (97) cobra solo desde el 9 nov (`librosPorCorreo: true`): el link de pago de GHL lleva a
  `/gracias?c=obra` y el flujo «Tu nuevo precio · entrega» (`327dd697-6e63-4f5a-8df4-0823faf7ffbc`, clon de «Acceso
  inmediato a app») hace: «Pago recibido» del producto Tu Precio Nuevo → alta en la app (el mismo webhook de El Número)
  → correo «Tus 8 libros» (`ghl/correos/html/obra-entrega.html`) → aviso a Javo → etiqueta `compro-97`.
  Los libros están en una carpeta de Drive de Javo compartida por link; ese link vive solo en el correo de GHL,
  nunca en este repo (es público). Para una edición nueva, se reemplaza el PDF dentro de esa carpeta.

## Reglas del estándar
Letra de 16 px o más · papel, sin fondo negro, sin degradés ni brillos · oro solo en líneas de 1 px,
versalitas y numerales · Cormorant Garamond titula y Literata se lee · sin flechas en los botones · castellano neutro, tuteo · nunca «gente» ni «gratis» · sin señales de falta de
dinero · datos con su fuente · sin emojis.

## Piel «Cordillera» (17 nov 2026, decisión de Javo)
Las dos páginas de Ailu pasan de la piel «Lago» al uva y la montaña de la /retiros original (la del video de Ailu):
noche `#24142A`, uva `#5A3868`, vino `#6B2A3D` (botones), ciruela `#C98BB4` (acentos sobre oscuro) y la cresta de la
cordillera de la original, que se dibuja al aparecer (`.cordillera`). Fondos claros, sin degradés ni brillos, con la calidad
de la home de TCD y de NEXOS. La voz es la de Ailu en primera persona (empresa de una sola persona: «Yo produzco todo lo demás»).
/retiros-2027 suma el video de Ailu (el VSL de /retiros, `6a809a85a6a03cda06aa203a.mp4`, 2 minutos: arranca mudo y el botón
lo reinicia con sonido; eventos `VideoConSonido` y `VideoCompleto`) y un testimonio en video (`69b4c186fb38ca137ba3fe0a.mov`).
Las agendas avisan que al reservar hay unas preguntas: la de 30 minutos usa el formulario «Form Agenda - Retiros»
y la de 15 minutos «Anfitriones del Sur · Agenda 15 minutos».

## Las tres herramientas de Ani Martínez (19 nov 2026)
Viven en `fijas/` porque son páginas enteras, con su propia marca, que no pasan por la piel de TCD:
`publicar.py` las copia tal cual a `site/`. En la subcuenta de GHL de Ani, cada paso lleva la misma
línea (`ghl-linea.html`) y la ruta decide el archivo.

- `fijas/ani-radiografia.html` → `/ani-radiografia` · el test de 14 preguntas (tres números + semilla de 7 días). Entrada fría desde pauta y bio.
- `fijas/ani-cuenta.html` → `/ani-cuenta` · la calculadora del costo acumulado del insomnio. Retargeting y previa a la llamada.
- `fijas/ani-noche.html` → `/ani-noche` · el protocolo guiado de 7 minutos para las tres de la mañana. Se usa de noche; va en oscuro entero.

Las tres tienen tres constantes arriba del `<script>`: el link del video, el endpoint de la IA y el webhook de GHL.
La lectura personalizada de la radiografía llama a `ani-martinez.vercel.app/api/lectura` (la key de Anthropic
vive ahí, nunca en la página). Mientras el endpoint no exista, la radiografía usa sus textos escritos a mano
y no se nota.

## La decisión · el libro de Roberto Páez (20 nov 2026)
Cinco páginas con la piel «Kensho» (`roberto/roberto.css` + `roberto/roberto.js`). Se editan en `roberto/`
y `python3 roberto/build.py` las arma en `fijas/` y `site/` (logo, imágenes de `imgs/roberto/`, iconos del
libro y los 42 días de `roberto/dias.json`, que sale del armado del libro con su página).
En la subcuenta de Roberto (embudo «Método Kensho» `OxFI1zADpxYcNRA8NDNC`, dominio ropaez.com), cada paso
lleva solo la línea: la ruta decide el archivo, como en las de Ani.

- `/la-decision` · la venta del libro (US$27, +US$17 con los correos de cada mañana).
- `/la-decision-sesion` · la sesión de 45 min con Roberto (US$97), justo después de pagar. `noindex`.
- `/la-decision-gracias` · confirmación; con `?s=1` muestra el calendario de la sesión. `noindex`.
- `/la-decision-capitulo-1` · el capítulo 1 sin costo (palabra clave LIBRO). El PDF está en `imgs/roberto/`.
- `/la-decision-hoy?d=N` · el ejercicio del día N con su página. Los correos diarios llevan aquí. `noindex`.
- `/la-decision-revision` · los 6 puntos que Roberto aprueba del libro, con «Apruebo / Quiero cambiar algo»; la respuesta
  sale por WhatsApp a Javo. Sin roberto.js (sin píxel). `noindex`. Solo títulos y páginas: el libro no va aquí.

En vivo desde el 20 nov 2026. Pasos en GHL (embudo `OxFI1zADpxYcNRA8NDNC`): la-decision `4fa3de2e-621e-4e44-b72d-818381366cb5`
(la original, con la línea y su panel SEO) · la-decision-sesion `1bf569b3-fdc1-4b45-a472-c8b862d7bc61` ·
la-decision-gracias `090649d7-0fc9-43db-8d0d-05ba846a8efb` · la-decision-capitulo-1 `8e7a3740-ef8d-48ed-8baf-89c38bbab413` ·
la-decision-hoy `23ae88d7-43dc-434f-96e7-afef4390ec76` · la-decision-revision `5e4fce58-e21f-4fff-82e1-6adf3cd7028d` (las cinco, clonadas de la primera; llevan su mismo panel SEO).

Los links de pago, el calendario y el PDF del capítulo van en `KX` arriba de `roberto/roberto.js`.
El libro completo NO va en este repo: su link vive solo en El Consultorio, en el valor personalizado
«La decisión · link del libro».

## Experiencias Patagónicas · correcciones de Ailu (25 nov 2026)
/retiros-2027 queda más corta y con jerga de eventos: portada con el video de venta (Wistia `kbqjv6ofp3`, lo monta `ep/ep.js`
desde `data-wistia`, porque el cargador no corre scripts de tipo módulo), para quién (3 fotos propias), el recorrido de lo que
resuelve Ailu, la calculadora con costos de referencia nuevos (US$ 170 casa privada y US$ 280 lodge, por persona y por noche),
la agenda arriba de los testimonios (3 videos), honorario fijo por tamaño de grupo (US$ 1.200, 1.800 y 2.500), Ailu con su foto
y las preguntas al final. Sin fotos de Unsplash: las fotos propias se escriben `F(carpeta/archivo,ancho)` y salen del CDN de
imágenes de su GHL. La película de portada, el programa por días y las fechas salieron de la página.
/retiros-preparacion es nueva (`ep/retiros-preparacion.html` → `site/retiros-preparacion.html`): la ve quien agenda. Qué traer,
todo lo que incluye la producción, un cronograma de ejemplo y las fechas 2027. Lleva `noindex`.

## Planes de clientes (/arelis) · privados
- `fijas/arelis.html` → `/arelis` (embudo «Planes de Negocio», paso ARELIS) · el plan de 90 días de Arelis Marimón.
  Hasta el 27 nov 2026 estaba pegado entero en el bloque de GHL; desde ese día va con la línea del cargador.
  `noindex` y sin píxel. Lo que dice sale de su plan en Claude; se actualiza acá cada vez que cambia el plan.
- `fijas/mapa-kensho-r7.html` → `ropaez.com/mapa-kensho-r7` (subcuenta de Roberto, embudo «Método Kensho») · la pizarra del negocio
  de Roberto al 30 nov 2026: números, plata, dónde se pierde la venta, campañas de fiestas, automatización, productos y pasos.
  `noindex`, sin píxel. La ruta no es obvia a propósito: tiene números y nombres de sus prospectos.
  Paso «KENSHO · Mapa del negocio (privado)» `8d34fee3-ebd0-4081-8f12-a3a9e781b319` (clonado de la-decision-revision el 30 nov 2026);
  panel SEO con su título y descripción, sin imagen y con la metaetiqueta `robots: noindex, nofollow`.

## KENSHO Senior (ropaez.com/kensho) · 3 preguntas antes del calendario (1 dic 2026)
- `fijas/kensho.html` → `site/kensho.html` · la página de los anuncios de Roberto Páez (copia del bloque de GHL más las 3 preguntas).
- El calendario «Entrevista de Diágnostico» se carga solo si pasa las 3. Cada «no» muestra la salida al capítulo 1.
- Las respuestas viajan en la dirección del widget y del formulario: `kensho_decision`, `kensho_plazo`, `kensho_inversion`
  (campos personalizados, ocultos en los dos formularios). La decisión va además a `botón_de_opción_1160d`, el campo
  «¿Qué decisión quieres tomar?» (antes «¿Qué te motiva a agendar?»), oculto en el formulario del calendario y es el que
  lee el workflow «GUÍA PDF SEGÚN SITUACIÓN». Si cambian las opciones 1 o 2, hay que revisar sus ramas.
- Segunda barrera en «Formulario Octubre 26'»: la pregunta de plata, obligatoria, con regla «Descalificar» para el «No».
- Formulario «KENSHO · No calificado» `bNj3ptKxnhFa6rnMJgYa` (nombre y correo, contacto fijo, lleva al capítulo 1).
- Etiquetas: «agenda-calificada» es un paso del workflow de la guía; «no-calificado», el workflow «KENSHO · etiqueta no-calificado».
- `KS`, al final de la página: `calendario`, `formNo` y `metaCalificada`
  (evento «AgendaCalificada» a Meta, apagado hasta el visto bueno).
- Sin píxel en `?rama=` ni fuera de ropaez.com.
- En vivo desde el 1 dic 2026: el paso /kensho (editor `0rgHqmX9XL1unSfDqeUD`) lleva solo la línea.
  El bloque anterior quedó en E:\Dev\_respaldos\kensho-bloque-ghl-2026-12-01.html.

## La piel v19 · la estética de los libros (17 dic 2026)
Aprobada por TCD sobre la muestra v19: papel con grano moteado, Fraunces que titula, la frase que da la vuelta sobre caja
dorada, portada teñida (lago en Colección Libres, noche en Tu Clínica Digital), bloques oscuros en colores de lomo y botón dorado.
- Páginas de `pages/` con piel orgánica (lista `ORG` de build.py): `src/v19.css` y `src/v19.js` (la caja), los pone `v19()` en build.py.
- /enero-cobrado y /programa-de-tu-centro (fijas): `python3 v19_fijas.py` pone o renueva su bloque `<!--v19-->` antes de `</head>`.
- Para quitarla de una página: sacarla de `ORG` (pierde también la orgánica) o agregar `data-sin-caja` a un título para dejarlo sin caja.
