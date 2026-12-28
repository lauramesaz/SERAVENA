# Bitácora del estratega de innovación

Una línea por semana: qué se propuso y en qué se basó.
Las propuestas vivas están en `../admin/propuestas.json` y se leen en
`clinicaseravena.com/admin/ideas.html`.

---

- **2026-08-20 · Tanda inicial (6 propuestas).** Redactadas a mano por Claude a partir de la
  auditoría del 19-20 de agosto, para que el panel no arranque vacío. Base: el diagnóstico de
  Search Console del 6 de agosto (2 de 11 páginas indexadas, falta de autoridad de dominio),
  la ausencia de Perfil de Empresa en Google, la ausencia de una página de equipo médico con
  nombres reales, y el recuento de palabras de las páginas de servicio. A partir de la semana
  que viene las genera el agente 7 según su manual.
- **2026-08-24 · 2 propuestas nuevas (W35-1, W35-2).** Búsqueda web hoy de las 5 consultas
  objetivo ('várices Medellín', 'flebólogo Medellín', 'eco doppler venoso Medellín',
  'escleroterapia Medellín', 'insuficiencia venosa Medellín'): Seravena no aparece en ninguna;
  dominan directorios (Doctoralia, Top Doctors) y clínicas competidoras (Franco Vascular,
  VARICLINIC, Flebosalud, Cardiovas IPS, entre otras). Revisando el propio código fuente del
  sitio encontré dos huecos concretos y verificables: (1) `insuficiencia-venosa.html` — la
  página construida para 'insuficiencia venosa Medellín' — no tiene 'Medellín' ni en el
  `<title>`, ni en el H1, ni en la meta description (solo 3 menciones técnicas de Medellín en
  todo el archivo, frente a 10 en `vascular.html` y `lipedema.html`); (2) la palabra 'flebólogo'
  —una de las 5 búsquedas objetivo— aparece una sola vez en todo el sitio y nunca en un título,
  H1 o meta description. Las 6 propuestas del 20-ago siguen en `propuesta` (4 días, no caducan
  todavía). Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-08-31 · 2 propuestas nuevas (W36-1, W36-2).** Repetí las 5 búsquedas objetivo: Seravena
  sigue sin aparecer en ninguna; misma competencia dominante que el 24-ago (Doctoralia, Top
  Doctors, Franco Vascular, Flebosalud, Cardiovas IPS) más otras nuevas vistas hoy (Vasculab, CF
  Medicina, Clínica Bedharma, y un sitio dedicado solo a "eco doppler venoso Medellín":
  dopplervenosomedellin.com). Las dos propuestas de la semana pasada (W35-1 y W35-2) ya están
  `hecha` desde el 27-ago. Revisando hoy el código fuente encontré dos huecos nuevos y
  verificables, ninguno repetido con las 6 propuestas del 20-ago que siguen en `propuesta` (11
  días, no caducan todavía): (1) ninguna de las 8 páginas del sitio raíz menciona un horario de
  atención — ni en el texto visible ni en el JSON-LD `MedicalClinic`, que no tiene el campo
  `openingHours` en ningún sitio — y `contacto.html` no tiene mapa embebido; (2) ninguna de las
  páginas de la competencia revisadas hoy ofrece una autoevaluación interactiva de síntomas,
  formato que el propio manual señala como no probado. Aviso a Laura: nota en GitHub con
  etiqueta `propuestas`.
- **2026-09-07 · 2 propuestas nuevas (W37-1, W37-2).** Repetí las 5 búsquedas objetivo: Seravena
  sigue sin aparecer en ninguna; misma competencia dominante que semanas anteriores (Doctoralia,
  Top Doctors, Franco Vascular, Flebosalud, Cardiovas IPS) más otras vistas hoy por primera vez
  (Vasculab, Centrolab, CFMEDICINA, Centro de Medicina Integrativa, dopplervenosomedellin.com,
  y AgendaPro Colombia como plataforma de reservas con página propia para 'escleroterapia
  Medellín'). Las propuestas del 20-ago (W34, 6) y del 31-ago (W36-1, W36-2) siguen en
  `propuesta`: ninguna lleva más de un mes, así que no marqué caducada ninguna. Antes de proponer
  comprobé que la 'Autoevaluación' que ya existe en `index.html` y `lipedema.html` es solo sobre
  lipedema, no sobre insuficiencia venosa/várices — así que W36-2 (autoevaluación venosa) sigue
  siendo un hueco real, no una propuesta ya cumplida por otro cambio. Revisando hoy el código
  encontré dos huecos nuevos y verificables, ninguno repetido: (1) de las 8 páginas raíz,
  `insuficiencia-venosa.html` es la única cuyo `<link rel="canonical">`, el `"url"` de su JSON-LD
  y su entrada en `sitemap.xml` apuntan a `/insuficiencia-venosa` sin extensión — y 3 enlaces
  internos del blog repiten el mismo error —, mientras el archivo real es `insuficiencia-venosa.html`;
  sin `_config.yml`, `.nojekyll` ni redirect en el repositorio, esa URL probablemente da 404 en
  GitHub Pages, justo en la página que se optimizó el 24-ago para 'insuficiencia venosa Medellín'.
  No pude confirmar el 404 en vivo (mismo bloqueo de red hacia clinicaseravena.com que ya
  registró el analista semanas anteriores), lo dejé anotado en la propuesta; (2) de las 8 páginas
  raíz, solo `insuficiencia-venosa.html` tiene enlaces `tel:+573052088204` — ni siquiera
  `contacto.html`, la página hecha para que te contacten, tiene botón de llamada directa, solo
  WhatsApp y correo. Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-09-14 · 2 propuestas nuevas (W38-1, W38-2).** Repetí las 5 búsquedas objetivo: Seravena
  sigue sin aparecer en ninguna; misma competencia dominante de semanas anteriores (Doctoralia,
  Top Doctors, Franco Vascular, Flebosalud, Cardiovas IPS, Vasculab, Centrolab, CFMEDICINA,
  dopplervenosomedellin.com) más otras vistas hoy por primera vez (Clínica Medellín/QuirónSalud,
  doctoramontenegro.com —con página propia 'Escleroterapia Medellín' a nombre de una médica—,
  Clínica Somos, MDE Care, Clínica CIC, Centro de Medicina Integrativa). Antes de proponer
  comprobé el estado de las 6 propuestas pendientes de W36 y W37 en el código (canonical de
  insuficiencia-venosa.html, enlaces `tel:` fuera de esa página, `openingHours`/mapa en
  contacto.html, autoevaluación venosa): ninguna se ha implementado todavía, así que no las
  repetí. La más antigua (W34, 20-ago) lleva 25 días en `propuesta` — no caduca hasta pasar el
  mes, así que no marqué ninguna caducada esta semana. Encontré dos huecos nuevos y verificables
  en el código, ninguno repetido: (1) los dos artículos del blog construidos para 'eco doppler
  venoso Medellín' y 'escleroterapia Medellín' (2 de las 5 búsquedas objetivo) no mencionan
  'Medellín' ni una sola vez en todo el archivo — ni en title, h1, meta description, cuerpo o
  JSON-LD —, un hueco más grave que el que tenía insuficiencia-venosa.html antes de corregirse
  el 24-ago; (2) el bloque JSON-LD `MedicalClinic`, repetido en las 8 páginas raíz, no tiene
  campo `geo` (latitud/longitud) en ninguna de ellas, pese a sí declarar dirección y teléfono.
  Sobre esta segunda la marqué con impacto bajo y dejé por escrito que es higiene técnica, no
  algo que por sí solo mueva el ranking local. Aviso a Laura: nota en GitHub con etiqueta
  `propuestas`.
- **2026-09-21 · 2 propuestas nuevas (W39-1, W39-2) + 6 propuestas caducadas.** Repetí las 5
  búsquedas objetivo: Seravena sigue sin aparecer en ninguna; misma competencia dominante de
  siempre (Doctoralia, Top Doctors, Franco Vascular, Flebosalud, Vasculab, Centrolab,
  dopplervenosomedellin.com, doctoramontenegro.com, Cardiovas IPS) más otras vistas hoy por
  primera vez (VARICLINIC, Derma Skin Care, Internista Vascular Medellín, Clínica Somos, Angiosur,
  MDE Care). Antes de proponer comprobé el estado de las 6 propuestas pendientes de W36-W38 en el
  código (canonical de insuficiencia-venosa.html, tel:, openingHours/mapa/geo en contacto.html,
  Medellín en los dos artículos del blog, autoevaluación venosa): ninguna se ha implementado
  todavía, así que no las repetí. Encontré dos huecos nuevos y verificables, ninguno repetido:
  (1) de las 8 páginas raíz, solo `insuficiencia-venosa.html` declara sus procedimientos con
  `availableService` en el JSON-LD `MedicalClinic`; `vascular.html` —la página con título literal
  "Várices y salud vascular en Medellín" y que además tiene en su cuerpo las secciones de
  Escleroterapia y eco doppler— no declara ninguno, pese a ser el mismo patrón ya probado en su
  página hermana; (2) leyendo el manual del Agente 6 (analista) confirmé que "Seravena tiene
  Perfil de Empresa en Google" —ya existe, y esta semana el propio agente sugirió una Novedad
  para publicarla ahí (registro.md, 20-sep)— pero ninguna de las 8 páginas raíz enlaza a Google
  Maps ni al perfil en ningún sitio (0 coincidencias de "google.com/maps", "goo.gl/maps" ni
  "maps.app.goo.gl" en todo el código), y el `sameAs` del JSON-LD solo lleva Instagram.
  Revisé también las propuestas antiguas: las 6 de la tanda del 20-ago (W34-1 a W34-6) llevaban
  32 días en `propuesta`, más de un mes, así que las marqué `caducada` con una frase cada una en
  `admin/propuestas.json` (campo `nota_caducidad`) en vez de repetirlas. La más relevante: W34-1
  ("crear el Perfil de Empresa") parece ya hecha —el hallazgo (2) de esta semana lo confirma—,
  así que dejé anotado que Laura la revise y la pase a `hecha` en vez de seguir en `propuesta`.
  También encontré, leyendo `_agente-blog/registro-relaciones.md`, que el trabajo de directorios
  de W34-4 ya lo lleva semana a semana el Agente relacionista público desde el 2-sep (mensajes
  listos para Lipedema Colombia, Asovascular, ACMV, ACHC, Clínica Las Vegas), así que lo marqué
  caducado para no duplicar seguimiento, no porque haya perdido sentido. Aviso a Laura: nota en
  GitHub con etiqueta `propuestas`.
- **2026-10-05 · 2 propuestas nuevas (W41-1, W41-2) + 2 propuestas caducadas.** Hice
  `git checkout main` + `git pull` (el checkout local estaba en HEAD separado tras el commit
  más reciente del relacionista; se actualizó sin tocar nada en producción). Repetí las 5
  búsquedas objetivo: Seravena sigue sin aparecer en ninguna; misma competencia dominante de
  siempre (Doctoralia, Top Doctors, Franco Vascular, Flebosalud, Internista Vascular Medellín,
  Clínica Somos, Centrolab, Cardiovas IPS, dopplervenosomedellin.com, CFMEDICINA, Angiosur, MDE
  Care, Clínica Bedharma, Clínica Medellín/QuirónSalud, Vasculab) más otras vistas hoy por
  primera vez (Centro Médico Buenos Aires Medellín, Venitas Medellín, Centro de Estéticas
  Medellín, Derma Skin Care). Antes de proponer comprobé en el código el estado de W40-1 (tel:
  en index.html) y W40-2 (MedicalClinic duplicado en insuficiencia-venosa.html): ninguna de las
  dos se ha implementado todavía, así que no las repetí. También comprobé que las 3 páginas
  nuevas de tratamiento creadas el 24-sep (varices-medellin, escleroterapia-medellin,
  eco-doppler-venoso-medellin) ya tienen tel:, geo, sameAs y @id consistentes con el resto del
  sitio, y que el FAQ visible y el JSON-LD `FAQPage` de los 4 artículos publicados esta semana
  coinciden palabra por palabra: nada que proponer ahí. Revisé las propuestas pendientes de más
  de un mes: W36-1 (horario + mapa, 31-ago, 35 días) y W36-2 (autoevaluación venosa, 31-ago, 35
  días) siguen en `propuesta` sin que nadie las apruebe y sin que se hayan implementado (comprobé
  el código: sigue sin existir `openingHours` ni horario visible, y la única autoevaluación que
  hay es de lipedema, no venosa), así que las marqué `caducada` con una nota cada una en vez de
  repetirlas; ambas siguen teniendo sentido, solo caduca el plazo. Encontré dos huecos nuevos y
  verificables, ninguno repetido: (1) de las 19 páginas raíz, `index.html` —la portada— es la
  ÚNICA que declara `<html lang="es">` genérico en vez de `lang="es-CO"` como las otras 18,
  contradiciendo su propio JSON-LD que ya dice `"inLanguage": "es-CO"`; es justo el tipo de señal
  de idioma/región relevante para el problema España-vs-Colombia diagnosticado el 28-sep; (2)
  ninguna página de servicio del sitio menciona un precio (0 coincidencias de '$' o 'COP' en
  vascular, varices-medellin, escleroterapia-medellin, eco-doppler-venoso-medellin,
  insuficiencia-venosa, contacto), mientras que buscando hoy 'eco doppler venoso Medellín'
  encontré que Cardiovas IPS ($275.000) y Centrolab ($316.000) sí publican el precio exacto de
  ese examen puntual de precio fijo —distinto del tratamiento de várices, que el propio blog de
  esta semana explica con razón que no tiene tarifa fija por paciente—. Aviso a Laura: nota en
  GitHub con etiqueta `propuestas`.
- **2026-09-28 · 2 propuestas nuevas (W40-1, W40-2).** Antes de proponer, hice `git checkout main`
  + `git pull` (el checkout local estaba en HEAD separado, 47 commits detrás de `origin/main`; se
  actualizó sin tocar nada en producción) y repasé todo lo que cambió desde el 21-sep: el sitio dio
  un salto grande esta semana — 3 páginas nuevas por tratamiento (`varices-medellin.html`,
  `escleroterapia-medellin.html`, `eco-doppler-venoso-medellin.html`, creadas el 24-sep), enlazadas
  en el menú, el sitemap y desde `vascular.html` y los 3 artículos del blog hermanos, cada una con
  su propio `MedicalClinic`/`availableService`/FAQ — esto cumple, de hecho, lo que pedía W34-5
  ('una página propia por tratamiento'), marcada caducada el 21-sep; no hacía falta repetirlo.
  También se añadió el enlace `tel:` y un mapa de Google Maps a `contacto.html` (parte de W36-1,
  que sigue abierta porque el horario y el `openingHours` todavía no están). Repetí las 5 búsquedas
  objetivo: Seravena sigue sin aparecer en ninguna; misma competencia dominante de siempre
  (Doctoralia, Top Doctors, Franco Vascular, Flebosalud, Centrolab, Cardiovas IPS, VARICLINIC,
  dopplervenosomedellin.com, doctoramontenegro.com, CFMEDICINA, Clínica Somos, Centro de Medicina
  Integrativa, Clínica Bedharma, MDE Care, Internista Vascular Medellín, Derma Skin Care). Antes de
  proponer comprobé el código de las propuestas abiertas (W37-1, W36-1, W36-2): ninguna se ha
  implementado todavía, así que no las repetí — pero sí hice un hallazgo importante sobre W37-1:
  el commit `25dafec` (24-sep, "Direcciones limpias sin .html en toda la web") migró las 90+
  páginas del sitio, a propósito, a URLs sin extensión (`/insuficiencia-venosa`, no
  `/insuficiencia-venosa.html`) en enlaces, canonical, JSON-LD y sitemap, con un script
  (`_agente-blog/limpiar-enlaces.py`) que corre antes de cada commit del blog. Comprobé que las 76
  URLs del sitemap y los canonical de las 12 páginas raíz están hoy, sin excepción, sin `.html`.
  Eso significa que W37-1 —que pedía justo lo contrario, volver a poner `.html` en el canonical de
  `insuficiencia-venosa.html`— quedó obsoleta: ejecutarla tal como está escrita rompería la
  consistencia que el resto del sitio ya tiene. No pude confirmar en vivo que `/insuficiencia-venosa`
  responda 200 (mismo bloqueo de red de siempre hacia clinicaseravena.com, confirmado de nuevo hoy
  con `curl`: `connect_rejected`), pero es un cambio deliberado, de sitio completo, ya en producción
  4 días sin reversión. Sigue teniendo menos de un mes (21 días), así que por la regla del manual no
  la marqué caducada yo misma — se lo dejo dicho aquí y en el aviso de GitHub para que Laura no la
  apruebe tal cual. Buscando huecos nuevos y verificables encontré dos, ninguno repetido: (1) de las
  12 páginas raíz, `index.html` —la portada— es la única sin ningún enlace `tel:` (tiene 4 botones
  de WhatsApp, cero de llamada), un vacío que quedó de W37-2 (ya marcada `hecha` el 22-sep, que
  nombraba `index.html` explícitamente entre las páginas a corregir); (2) `insuficiencia-venosa.html`
  es la única página con 2 bloques `MedicalClinic` en su JSON-LD en vez de 1 (uno incompleto, anidado
  como `publisher` sin `address`/`geo`/`availableService`/`@id`, y un segundo completo pero también
  sin `@id`), mientras las otras 11 páginas raíz usan un único bloque con
  `"@id": "https://www.clinicaseravena.com/#clinica"` referenciado desde `MedicalWebPage` — quedó
  sin migrar al patrón que sí llegó al resto del sitio. Aviso a Laura: nota en GitHub con etiqueta
  `propuestas`, incluyendo el aviso sobre W37-1.
- **2026-10-12 · 2 propuestas nuevas (W42-1, W42-2) + 1 propuesta caducada (W37-1).** Repetí las 5
  búsquedas objetivo: Seravena sigue sin aparecer en ninguna; misma competencia dominante de
  siempre (Doctoralia como directorio más visible en las 5 búsquedas, Vasculab, Centrolab,
  cirujanos vasculares independientes con perfil en Doctoralia). No encontré competidores nuevos
  esta semana, a diferencia de semanas anteriores. Antes de proponer comprobé en el código el
  estado de las propuestas pendientes: W41-1 (`lang="es"` en index.html, debería ser `es-CO`),
  W41-2 (precio del eco doppler sin publicar), W40-1 (sin `tel:` en index.html) y W40-2 (JSON-LD
  duplicado en insuficiencia-venosa.html) — ninguna se ha implementado todavía, así que no las
  repetí. Sí revisé a fondo W37-1 (canonical de insuficiencia-venosa.html, 7-sep, 35 días en
  `propuesta`, más de un mes): comprobé hoy que las 94 páginas del sitio con `<link
  rel="canonical">` lo declaran sin '.html' sin ninguna excepción, y que el sitemap tiene 0 URLs
  con '.html' de 93 — la migración de 'direcciones limpias' del 24-sep ya cubre todo el sitio, sin
  reversión en 18 días. Ejecutar W37-1 tal como está escrita rompería esa consistencia en vez de
  corregir algo, así que la marqué `caducada` con la explicación en `admin/propuestas.json`.
  Buscando huecos nuevos en el código encontré dos, ninguno repetido con lo pendiente: (1)
  `blog/eco-doppler-venoso-que-es.html` tiene hoy `<title>` y `<h1>` casi idénticos a los de la
  página de servicio `eco-doppler-venoso-medellin.html` — las dos páginas atacan la misma keyword
  exacta, 'eco doppler venoso Medellín', una canibalización que contradice la regla explícita del
  manual (§2b.8); comprobé que el artículo hermano de escleroterapia sí sigue esa regla hoy
  (título '¿Duele la escleroterapia? Cómo funciona', sin competir con `escleroterapia-medellin.html`),
  así que hay un patrón ya corregido en el propio sitio para hacer lo mismo con el de eco doppler;
  (2) 14 archivos del sitio (15 apariciones, contando las 2 de insuficiencia-venosa.html) declaran
  `"medicalSpecialty": "Vascular"` en su JSON-LD, un valor que confirmé hoy que NO existe en la
  enumeración oficial `MedicalSpecialty` de schema.org — el valor correcto es 'Cardiovascular'; un
  valor de enumeración no reconocido se descarta al validar los datos estructurados, así que esas
  páginas no le están confirmando a Google, de forma válida, la especialidad médica de la clínica.
  Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-10-26 · 2 propuestas nuevas (W44-1, W44-2).** Repetí las 5 búsquedas objetivo: Seravena
  sigue sin aparecer en ninguna; los resultados de hoy fueron en general más genéricos que otras
  semanas (mucho resultado turístico o clínico fuera de Medellín mezclado), pero donde sí salió
  algo local se repite el mismo patrón de siempre: Doctoralia como directorio dominante y
  Centrolab para eco doppler venoso. No encontré competidor nuevo que no hubiera visto ya en
  semanas anteriores. Antes de proponer comprobé en el código el estado de las 8 propuestas
  pendientes (W40-1 tel: en index.html, W40-2 JSON-LD duplicado en insuficiencia-venosa.html,
  W41-1 lang="es" en index.html, W41-2 precio del eco doppler, W42-1 canibalización del artículo
  de eco doppler, W42-2 medicalSpecialty inválido, W43-1 títulos largos, W43-2 Open Graph):
  ninguna se ha implementado todavía, así que no las repetí; ninguna lleva más de 30 días en
  `propuesta` (la más antigua, W40-1 y W40-2 del 28-sep, lleva 28 días), así que no caduqué
  ninguna esta semana. Encontré dos huecos nuevos y verificables en el código, ninguno repetido:
  (1) `varices-medellin.html` ya junta 'Flebólogo' y 'Medellín' en su propio H2 desde que se
  hizo la propuesta W35-2 (24-ago, ya `hecha`), pero su página hermana `vascular.html` tiene la
  misma sección con un H2 que dice solo 'Qué hace un flebólogo', sin 'Medellín' — y ninguna de
  las dos tiene la palabra 'flebólogo' en su meta description real (confirmé con grep que no
  aparece en ningún `<title>` ni meta description de todo el sitio), pese a ser una de las 5
  búsquedas objetivo; (2) comparé con un script la fecha del último commit de git de cada una de
  las 18 páginas raíz que están en `sitemap.xml` contra su propio `<lastmod>`: las 18 están
  desactualizadas (2 a 35 días de diferencia). El caso más claro: el commit del 20-oct que corrigió
  en toda la web el usuario de Instagram (estaba mal puesto) tocó las 18 páginas el mismo día, y
  ninguna quedó con `<lastmod>` del 20-oct en el sitemap. Comprobé también que las 7 páginas fuera
  del sitemap (`cotizador.html`, `ig.html`, `politica-privacidad.html`, `resena.html`,
  `aliados.html`, `alianza-cali.html`, `alianza-cali-plan.html`) están así a propósito, todas con
  `noindex`, así que eso no es un hueco. Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-10-19 · 2 propuestas nuevas (W43-1, W43-2).** Repetí las 5 búsquedas objetivo: Seravena
  sigue sin aparecer en ninguna; misma competencia dominante de siempre (Doctoralia como directorio
  más visible en las 5 búsquedas, Top Doctors, Centrolab para eco doppler, varios cirujanos
  vasculares independientes con perfil propio en Doctoralia). No encontré competidores nuevos esta
  semana. Antes de proponer comprobé en el código el estado de las 6 propuestas pendientes (W40-1
  tel: en index.html, W40-2 JSON-LD duplicado en insuficiencia-venosa.html, W41-1 lang="es" en
  index.html, W41-2 precio del eco doppler, W42-1 canibalización del artículo de eco doppler, W42-2
  medicalSpecialty inválido): ninguna se ha implementado todavía, así que no las repetí; ninguna
  lleva más de 30 días en `propuesta` (las más antiguas, W40-1 y W40-2, llevan 21 días), así que no
  caduqué ninguna esta semana. Leí también `_agente-blog/registro-relaciones.md` (semana del 14-oct)
  para no duplicar: el hallazgo de esa semana sobre el perfil de Doctoralia del Dr. José David Puerta
  Rojas (existe, menciona a Seravena, pero no enlaza a clinicaseravena.com) ya está siendo seguido por
  el agente relacionista, así que no lo convertí en propuesta propia. Encontré dos huecos nuevos y
  verificables en el código, ninguno repetido: (1) medí con un script (no a ojo con bash, que falla
  con tildes) los caracteres reales del `<title>` de las 20 páginas raíz: 6 superan el límite de 60
  caracteres del manual — `profesionales.html` con 76 (el peor del sitio), `eco-doppler-venoso-medellin.html`
  con 64 (la única de las 6 que es una de las 5 búsquedas objetivo), `guia-lipedema-medicos.html` y
  `test-lipedema.html` con 64, `sobre.html` con 63 y `lipedema-colombia.html` con 62; (2) conté las
  etiquetas Open Graph de las 20 páginas raíz: `vascular.html` y `lipedema.html` —las dos páginas
  pilar de cada línea de negocio— tienen 0, igual que `contacto.html`, `preguntas.html`, `proceso.html`
  y `profesionales.html`, mientras las páginas nuevas de tratamiento y los 85 artículos del blog sí
  las tienen completas; sin ellas, al compartir esas páginas por WhatsApp —el canal que más se usa en
  Colombia para recomendar una clínica— el enlace llega sin título, sin imagen y sin descripción.
  Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-11-02 · 2 propuestas nuevas (W45-1, W45-2) + 2 propuestas caducadas (W40-1, W40-2).**
  Hice `git checkout main` + `git pull` (el checkout local estaba en HEAD separado tras el commit
  más reciente del blog; se actualizó sin tocar nada en producción). Repetí las 5 búsquedas
  objetivo: Seravena sigue sin aparecer en ninguna; los resultados de hoy fueron en general más
  genéricos (mucha literatura médica y turismo, poco local real), y donde sí apareció algo de
  Medellín se repite lo ya visto en semanas anteriores (Doctoralia como directorio dominante,
  Centrolab para eco doppler venoso, y un competidor nuevo de turismo médico, mde-care-2026.vercel.app,
  con páginas en inglés para cirugía vascular en Medellín). Antes de proponer comprobé en el código
  el estado de las 10 propuestas pendientes (W40-1 tel: en index.html, W40-2 JSON-LD duplicado en
  insuficiencia-venosa.html, W41-1 lang="es" en index.html, W41-2 precio del eco doppler, W42-1
  canibalización del artículo de eco doppler, W42-2 medicalSpecialty inválido, W43-1 títulos largos,
  W43-2 Open Graph, W44-1 flebólogo, W44-2 lastmod del sitemap): ninguna repetida. Hallazgo aparte
  (no cuenta como propuesta, lo anoto para que Laura lo confirme): W43-2 (etiquetas Open Graph en
  `vascular.html` y `lipedema.html`) parece ya implementada — confirmé hoy 7 etiquetas `og:` completas
  en las dos páginas — aunque sigue en estado `propuesta` porque no le toca aún un mes y no me
  corresponde marcarla `hecha`. W40-1 y W40-2 (28-sep) llevan 35 días en `propuesta` sin aprobarse
  ni implementarse (comprobé hoy: `index.html` sigue sin ningún `tel:`, `insuficiencia-venosa.html`
  sigue con 2 bloques `MedicalClinic`), así que las marqué `caducada` con una nota cada una; ambas
  siguen teniendo sentido, solo caduca el plazo. Encontré dos huecos nuevos y verificables, ninguno
  repetido: (1) revisando la ficha real del único médico con nombre que tiene el sitio
  (`dr-jose-david-puerta-rojas.html`, ya usada como `reviewedBy` en `clinica-lipedema-medellin.html`)
  vi que su propia meta description dice literalmente que atiende "várices e insuficiencia venosa"
  —2 de las 5 búsquedas objetivo—, pero ninguna de las 5 páginas vasculares lo nombra ni lo enlaza:
  las 5 siguen firmadas por la organización genérica "Equipo médico de Seravena"; (2) con grep conté
  las menciones de "El Poblado" (el barrio real del consultorio) en las 5 páginas vasculares:
  `varices-medellin.html` (6), `escleroterapia-medellin.html` (1) y `eco-doppler-venoso-medellin.html`
  (1) sí lo mencionan en la misma frase de cierre con la dirección completa; `vascular.html` —la
  página pilar de todo el racimo— e `insuficiencia-venosa.html` tienen 0. Aviso a Laura: nota en
  GitHub con etiqueta `propuestas`.
- **2026-11-09 · 2 propuestas nuevas (W46-1, W46-2) + 2 propuestas caducadas (W41-1, W41-2).**
  Esta semana, por primera vez, tuve datos reales de Search Console (`_agente-blog/mapa-palabras.md`,
  leído el 7-nov-2026, Colombia, 90 días) en vez de solo búsqueda web y lectura de código. Repetí
  también las 5 búsquedas objetivo en Google: Seravena sigue sin aparecer en ninguna, mismo panorama
  de siempre (Doctoralia, Top Doctors y las clínicas de otras semanas), aunque hoy 3 de las 5 búsquedas
  devolvieron sobre todo literatura médica y no listados locales, sin competidor nuevo. El hallazgo
  real vino de los propios datos de Google: la tabla de `mapa-palabras.md` muestra que
  `/escleroterapia-medellin` YA está en posición 5 para 'escleroterapia en medellin' —la mejor posición
  que he visto en toda la misión para una de las 5 búsquedas objetivo—, pero su página hermana
  `/insuficiencia-venosa` también aparece para la misma búsqueda, mucho peor posicionada (68-69), porque
  tiene contenido real de escleroterapia (un `MedicalProcedure` en su JSON-LD, un paso del proceso y una
  pregunta frecuente con precios) sin un solo enlace hacia la página dueña; lo confirmé con grep en el
  código. De espejo, la propia búsqueda de `/insuficiencia-venosa` ('insuficiencia venosa Medellín') casi
  no aparece, y cuando aparece es "por escleroterapia, no por su búsqueda" (cita literal del archivo). De
  ahí salió W46-1. Buscando con grep en todo el repositorio confirmé que el campo `priceRange` no existe
  en ningún archivo del sitio, pese a que `precios.html` ya publica 7 cifras reales en pesos colombianos
  (de $300.000 a $10.000.000); de ahí W46-2, que solo pide declarar en el JSON-LD lo que la web ya hace
  público, sin inventar ningún precio nuevo. Antes de proponer comprobé en el código el estado de las 9
  propuestas pendientes (W41-1 lang="es" en index.html, W41-2 precio del eco doppler, W42-2
  medicalSpecialty inválido, W43-1 títulos largos, W43-2 Open Graph, W44-1 flebólogo, W44-2 lastmod del
  sitemap, W45-1 Dr. Puerta Rojas en las páginas vasculares, W45-2 'El Poblado' en vascular.html e
  insuficiencia-venosa.html): ninguna se ha implementado todavía. Dos de ellas, W41-1 y W41-2, llevan 35
  días en `propuesta`, más de un mes, así que las marqué `caducada` con una nota cada una en vez de
  repetirlas; en W41-2 anoté que, aunque el eco doppler sigue sin precio publicado, sí se publicó precio
  real de escleroterapia/espuma/endoláser en `insuficiencia-venosa.html` y `precios.html` desde que se
  propuso el 5-oct — un avance parcial que vale la pena que Laura conozca. También noté, sin que cuente
  como propuesta, que W43-2 (Open Graph) sigue confirmándose como ya implementada en `vascular.html` y
  `lipedema.html` (7 etiquetas `og:` cada una), igual que la semana pasada; sigue en `propuesta` porque no
  me corresponde marcarla `hecha`. Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-11-23 · 2 propuestas nuevas (W48-1, W48-2) + 2 propuestas caducadas (W43-1, W43-2).** Repetí las
  5 búsquedas objetivo en Google: Seravena sigue sin aparecer en ninguna; el panorama fue el mismo de
  siempre, dominado por Doctoralia (listados de cirujanos vasculares y flebólogos independientes en
  Medellín, varios con consultorio en El Poblado o El Tesoro) y Centrolab para eco doppler venoso; no
  encontré un competidor nuevo que no hubiera visto ya en semanas anteriores. Antes de proponer leí
  `mapa-palabras.md` (sigue con los datos del 7-nov, sin `seguimiento-busquedas.py` todavía) y la sección
  "Semana del 23-nov-2026" de `registro-seo-semanal.md` (cifras agregadas, sin tabla por palabra clave de
  Colombia todavía) y comprobé en el código el estado de las 8 propuestas pendientes (W43-1 títulos
  largos, W43-2 Open Graph, W44-1 flebólogo en vascular.html, W44-2 lastmod del sitemap, W45-1 Dr. Puerta
  Rojas en páginas vasculares, W45-2 'El Poblado', W46-1 insuficiencia-venosa.html cediéndole posición a
  escleroterapia, W46-2 priceRange, W47-1 aggregateRating, W47-2 horario/openingHours): ninguna completa,
  pero varias con avance real que anoto aquí sin que cuente como propuesta nueva: W43-2 (Open Graph) quedó
  del todo hecha esta semana (ya las 7 páginas que pedía tienen las 7 etiquetas `og:`); W45-1 (Dr. Puerta
  Rojas) pasó de 0 a 2 de las 5 páginas vasculares (`vascular.html` y `varices-medellin.html` ya lo
  nombran y enlazan); W44-1 (flebólogo) y W46-1 (enlace a escleroterapia) avanzaron a medias: el cuerpo de
  `vascular.html` ya dice "flebólogo en Medellín" y el paso "Plan a tu medida" de `insuficiencia-venosa.html`
  ya enlaza a `escleroterapia-medellin`, pero en ambos casos falta la parte que pedía el título de la
  propuesta (el H2 y la meta description en un caso, la pregunta de precios y la meta `keywords` en el
  otro). W43-1 (títulos largos) solo avanzó en `sobre.html` (ya corregido); los otros 5 títulos, incluido
  el de `eco-doppler-venoso-medellin.html` que cambió de texto pero sigue en 64 caracteres, siguen sin
  corregirse. W43-1 y W43-2 llevan 35 días en `propuesta` (más de un mes), así que las marqué `caducada`
  con una nota cada una: W43-2 porque parece enteramente hecha y solo falta que Laura la confirme, W43-1
  porque sigue pendiente en 5 de 6 páginas. Buscando huecos nuevos y verificables con grep encontré dos,
  ninguno repetido con lo pendiente: (1) `vascular.html` y `varices-medellin.html` ya tienen, desde
  agosto, una sección entera sobre qué es un flebólogo, pero ninguna de sus 16 preguntas frecuentes
  combinadas (7 y 9) usa la palabra 'flebólogo' ni en el `qa-card` visible ni en el `FAQPage`, pese a ser
  una de las 5 búsquedas objetivo — de ahí salió W48-1; (2) la fila 13 de `mapa-palabras.md` ("médico
  vascular Medellín → /vascular") dice textualmente que la única aparición de esa búsqueda en Colombia en
  90 días cayó "en un artículo" del blog, no en `/vascular`; confirmé con grep que `vascular.html` solo
  menciona 'médico vascular' dentro de una pregunta frecuente sin la palabra 'Medellín' cerca, y que su
  meta description tampoco la tiene — de ahí salió W48-2. Aviso a Laura: nota en GitHub con etiqueta
  `propuestas`.
- **2026-11-16 · 2 propuestas nuevas (W47-1, W47-2) + 1 propuesta caducada (W42-2).** Repetí las 5
  búsquedas objetivo: Seravena sigue sin aparecer en ninguna; esta semana casi no salió competencia local
  nueva ni de siempre, los resultados fueron sobre todo literatura médica, tesis y Doctoralia (apareció,
  entre otros, el propio perfil de Doctoralia del Dr. José David Puerta Rojas para 'eco doppler venoso
  Medellín', pero ese hallazgo ya lo sigue el agente relacionista desde el 19-oct, no lo repito). Antes de
  proponer leí la sección "Semana del 16-nov-2026" que la revisión SEO de esta misma mañana dejó en
  `registro-seo-semanal.md` y comprobé en el código el estado de las 9 propuestas pendientes (W42-2
  medicalSpecialty inválido, W43-1 títulos largos, W43-2 Open Graph, W44-1 flebólogo, W44-2 lastmod del
  sitemap, W45-1 Dr. Puerta Rojas en páginas vasculares, W45-2 'El Poblado', W46-1 insuficiencia-venosa.html
  cediéndole posición a escleroterapia, W46-2 priceRange): ninguna repetida. Hallazgo aparte sobre W46-1
  (no cuenta como propuesta nueva): confirmé con grep que el enlace a `escleroterapia-medellin` en el paso
  'Plan a tu medida' de `insuficiencia-venosa.html` YA existe, lo añadió la sesión de Laura del 13-nov (ver
  `registro-seo-semanal.md`, "Plan orgánico 13-nov-2026") sin que nadie marcara la propuesta como `hecha`,
  así que sigue en `propuesta`, pero Laura puede confirmarlo y cerrarla. También confirmé que las etiquetas
  Open Graph de W43-2 ya están completas en `contacto.html`, `preguntas.html`, `proceso.html` y
  `profesionales.html` (3 etiquetas cada una), además de `vascular.html` y `lipedema.html`: esa propuesta
  parece enteramente implementada, aunque no me toca marcarla `hecha`. W42-2 (medicalSpecialty inválido,
  12-oct) lleva 35 días en `propuesta` sin aprobarse ni implementarse, comprobé hoy que las mismas páginas
  siguen con `"Vascular"` en vez de `"Cardiovascular"`, así que la marqué `caducada` con una nota; sigue
  teniendo sentido, solo caduca el plazo. Encontré dos huecos nuevos y verificables en el código, ninguno
  repetido con lo pendiente: (1) el sitio ya muestra en su propia portada y en `vascular.html` una
  calificación real de Google de 4,9 (el sello "4,9 en Google" de `index.html`, línea 198, y el bloque
  "Opiniones reales de Google" de `vascular.html`, línea 385, ambos enlazados a la ficha real de Seravena
  en Google Maps), pero ese dato no está en ningún JSON-LD: confirmé con grep que `aggregateRating` no
  aparece en ningún archivo del sitio. De ahí salió W47-1, que no inventa el número de reseñas (falta y
  solo Laura lo puede confirmar en su ficha de Google Empresa) y solo declara el 4,9 que la propia web ya
  publica; (2) confirmé con grep que ni el texto visible de `contacto.html` ni ningún JSON-LD
  `MedicalClinic` del sitio mencionan un horario de atención (0 coincidencias de "openingHours",
  "horario", "a.m." o "p.m." en los 20 archivos raíz), el mismo hueco que propuse el 31-ago (W36-1) y que
  caducó el 5-oct sin aprobarse; desde entonces esa página sí recibió el botón de llamada y el mapa
  embebido (parte de la misma propuesta vieja), pero el horario nunca se escribió, y han pasado 11 semanas
  desde el primer aviso. De ahí salió W47-2. Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-11-30 · 2 propuestas nuevas (W49-1, W49-2) + 2 propuestas caducadas (W44-1, W44-2).** Repetí las 5
  búsquedas objetivo en Google: Seravena sigue sin aparecer en ninguna; panorama igual al de siempre
  (Doctoralia domina las 5, con perfiles individuales de cirujanos vasculares y flebólogos en Medellín —
  varios con consultorio en El Poblado o El Tesoro— que sí publican precio de consulta, de qué universidad
  son egresados y sus áreas de flebología/escleroterapia; Centrolab para eco doppler venoso; mucha
  literatura médica y tesis de la Universidad de Antioquia mezclada en los resultados). No encontré un
  competidor nuevo que no hubiera visto ya en semanas anteriores. Antes de proponer leí la sección "Semana
  del 30-nov-2026" que la revisión SEO de esta misma mañana dejó en `registro-seo-semanal.md` y comprobé en
  el código el estado de las 10 propuestas pendientes (W44-1 flebólogo en vascular.html, W44-2 lastmod del
  sitemap, W45-1 Dr. Puerta Rojas en páginas vasculares, W45-2 'El Poblado', W46-1 insuficiencia-venosa.html
  cediéndole posición a escleroterapia, W46-2 priceRange, W47-1 aggregateRating, W47-2 horario/openingHours,
  W48-1 pregunta 'flebólogo' en el FAQ, W48-2 'médico vascular Medellín' en vascular.html): ninguna completa.
  W44-1 y W44-2 llevan 35 días en `propuesta` (más de un mes), así que las marqué `caducada` con una nota
  cada una: W44-1 (H2 y meta description con 'Flebólogo en Medellín') sigue pendiente —comprobé que el H2 de
  `vascular.html` (línea 508) sigue sin cambiar y las dos meta description siguen sin la palabra
  'flebólogo'—, mientras que W44-2 (lastmod del sitemap congelado) parece ya resuelta por completo: comprobé
  que `vascular.html`, `lipedema.html`, `varices-medellin.html`, `escleroterapia-medellin.html` y
  `eco-doppler-venoso-medellin.html` tienen hoy `lastmod` 2026-11-29 en el sitemap, la misma fecha real en
  que se tocaron por la sesión "Noche SEO del 29-nov-2026"; dejo la confirmación para que Laura la cierre, no
  me corresponde marcarla `hecha`. Encontré dos huecos nuevos y verificables, ninguno repetido con lo
  pendiente: (1) la propia revisión SEO de hoy, en `registro-seo-semanal.md`, avisa textualmente que Google
  indexa con apariciones las versiones `.html` de `blog/anticonceptivos-y-varices` y
  `blog/manchas-tobillos-causas`, pese a que confirmé con grep que las dos ya declaran
  `<link rel="canonical">` hacia la versión sin extensión y que el sitemap solo lista esa versión limpia; el
  sitio no tiene archivo `_redirects` ni configuración de Jekyll, así que GitHub Pages sirve el mismo archivo
  por las dos rutas sin redirigir nunca una a la otra y Google sigue repartiendo señales entre ambas — de ahí
  salió W49-1, que no pide tocar ningún archivo sino usar la herramienta de eliminación temporal de Search
  Console; (2) revisando la página del único médico con nombre propio del sitio (`dr-jose-david-puerta-rojas.html`)
  confirmé con grep que no menciona ninguna universidad, año de egreso, número de registro médico ni años de
  experiencia, ni los declara en su JSON-LD (`alumniOf` e `identifier` no existen en el archivo), mientras que
  en la búsqueda de hoy para 'flebólogo Medellín' varios perfiles de la competencia en Doctoralia sí publican
  de qué universidad egresó el médico — de ahí salió W49-2, que deja claro que los datos reales los aporta
  Laura, sin inventar ninguno. Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-12-14 · 2 propuestas nuevas (W51-1, W51-2) + 2 propuestas caducadas (W46-1, W46-2).** Repetí las 5
  búsquedas objetivo en Google: Seravena sigue sin aparecer en ninguna; panorama igual a semanas anteriores
  (Doctoralia domina las 5 con perfiles individuales de médicos en El Poblado o El Tesoro —hoy aparecieron,
  entre otros, Bernardo León Upegui Osorio, David Rodríguez Ramos y Santiago Restrepo Giraldo, todos con
  flebología/escleroterapia entre sus áreas—, y Centrolab para eco doppler venoso); no encontré un competidor
  nuevo que no hubiera visto ya en semanas anteriores. Antes de proponer comprobé en el código el estado de
  las 10 propuestas pendientes (W46-1 insuficiencia-venosa.html cediéndole posición a escleroterapia, W46-2
  priceRange, W47-1 aggregateRating, W47-2 horario/openingHours, W48-1 pregunta 'flebólogo' en el FAQ, W48-2
  'médico vascular Medellín', W49-1 Search Console/.html duplicado, W49-2 credenciales del Dr. Puerta Rojas,
  W50-1 test-varices, W50-2 video eco doppler): ninguna completa, pero dos con hallazgos que anoto aquí sin
  que cuenten como propuesta nueva. W48-2 (pedía juntar 'médico vascular' y 'Medellín' en la meta description
  y en una pregunta existente de `vascular.html`): comprobé que apareció una pregunta frecuente NUEVA
  ('¿Dónde hay un médico vascular en Medellín?', con la frase exacta) y un H2 nuevo ('¿Dónde consultar a un
  médico vascular en Medellín?'), distintos de lo que pedía la propuesta pero que logran lo mismo; la meta
  description, eso sí, sigue sin la frase. W46-1 avanzó a medias: el paso 'Plan a tu medida' de
  `insuficiencia-venosa.html` ya enlaza a `escleroterapia-medellin` (antes no), pero la pregunta de precios y
  la meta `keywords` siguen igual. W46-1 y W46-2 llevan 35 días en `propuesta` (más de un mes), así que las
  marqué `caducada` con una nota cada una; ambas siguen teniendo sentido, solo caduca el plazo de repetirlas.
  Buscando huecos nuevos, pregunta por pregunta con un script, encontré algo que no esperaba: desde hace
  semanas (sin que quedara registrado en ninguna propuesta ni aviso), `vascular.html`, `varices-medellin.html`,
  `escleroterapia-medellin.html` y `eco-doppler-venoso-medellin.html` ya mencionan y enlazan al Dr. José David
  Puerta Rojas en el cuerpo y ya tienen una pregunta frecuente '¿Dónde...Medellín?' con dirección completa,
  médico y WhatsApp (patrón `_faq29`) — pero `insuficiencia-venosa.html`, la página de una de las 5 búsquedas
  objetivo, se quedó con CERO menciones del médico y CERO preguntas de ese patrón. Comparando además, pregunta
  por pregunta, sus 10 FAQ visibles contra las 10 del JSON-LD `FAQPage`, 6 no coinciden palabra por palabra
  (ni la pregunta ni, en varios casos, la respuesta) — comprobé que ninguna otra de las 5 páginas vasculares
  tiene ese problema. De ahí salió W51-1, que junta los tres arreglos de esa sola página. Por separado,
  revisando el commit de ayer (13-dic, `922cfcd`, de la propia Laura) vi que añadió a `lipedema.html` un
  enlace a las opiniones de Doctoralia del Dr. Puerta Rojas junto a su nombre, con un atajo nuevo
  (`opinion-doctoralia.html`) para pedirlas por WhatsApp; confirmé con grep que las otras 4 páginas vasculares,
  que ya lo mencionan, no tienen ese mismo enlace, y que el registro del agente relacionista lleva más de 8
  semanas anotando que su perfil de Doctoralia sigue sin ninguna reseña. De ahí salió W51-2, que solo replica
  el enlace que Laura ya decidió usar. Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-12-07 · 2 propuestas nuevas (W50-1, W50-2) + 2 propuestas caducadas (W45-1, W45-2).** Repetí las 5
  búsquedas objetivo en Google: Seravena sigue sin aparecer en ninguna; panorama igual a semanas anteriores
  (dominan Doctoralia y Centrolab, con perfiles individuales de cirujanos vasculares/flebólogos en Medellín
  —varios en El Poblado o El Tesoro— que publican precio de consulta y universidad de egreso; ningún
  competidor nuevo). Antes de proponer leí la sección "Semana del 7-dic-2026" de `registro-seo-semanal.md`
  (cifras del 8-nov al 5-dic: 99 clics, 13.633 impresiones, posición media 17,0; confirma otra vez que
  "escleroterapia medellin" tiene su segunda posición en `/insuficiencia-venosa`, no en su propia página —
  sigue siendo W46-1, pendiente, sin repetir) y comprobé en el código el estado de las 10 propuestas
  pendientes: W45-1 (Dr. Puerta Rojas en 5 páginas vasculares) y W45-2 ('El Poblado' en vascular.html e
  insuficiencia-venosa.html) llevan 35 días en `propuesta` sin aprobarse, así que las marqué `caducada`
  con una nota cada una: W45-1 sin ningún avance (las 5 páginas siguen con la organización genérica como
  `reviewedBy`, dos ni siquiera tienen el campo); W45-2 con avance parcial real —`vascular.html` ya
  menciona 'El Poblado' 4 veces, antes 0, aparentemente hecho por otra sesión sin marcarlo— pero
  `insuficiencia-venosa.html` sigue en 0. Las demás 8 pendientes (W46-1, W46-2, W47-1, W47-2, W48-1, W48-2,
  W49-1, W49-2) llevan menos de un mes o avanzan sin cerrarse del todo: ninguna repetida. Buscando huecos
  nuevos evité la trampa de proponer "más contenido": confirmé con grep que `test-lipedema.html` existe y
  está enlazado desde 7 páginas del racimo lipedema, pero ninguna de las 5 páginas vasculares objetivo
  tiene un test propio ni existe ningún archivo `test-varices` en la raíz — de ahí salió W50-1, que
  reutiliza (no inventa) un formato ya construido y aprobado, esta vez para várices e insuficiencia venosa,
  que sí son 2 de las 5 búsquedas de la misión. También confirmé con grep que ningún archivo del sitio
  declara `VideoObject` en su JSON-LD, y que el único video de toda la web es un clip de ambientación de
  marca sin voz (`proceso.html`, `fabric-flow.mp4`); ninguna de las 5 páginas vasculares tiene video
  educativo — de ahí salió W50-2 (video corto real del eco doppler venoso, para la ficha de Google y su
  página dueña), dejando explícito que no pude confirmar si los competidores de Doctoralia usan video en
  sus perfiles: es una hipótesis parcial sobre la ventaja frente a ellos, no una comparación confirmada; el
  hueco propio sí lo está. Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-12-21 · 1 propuesta nueva (W52-1) + 2 propuestas caducadas (W47-1, W47-2).** Repetí las 5 búsquedas
  objetivo en Google: Seravena sigue sin aparecer en ninguna; panorama igual a semanas anteriores (Doctoralia
  domina las 5 con perfiles individuales de médicos en El Poblado o El Tesoro —hoy aparecieron de nuevo
  Bernardo León Upegui Osorio, David Rodríguez Ramos y Santiago Restrepo Giraldo, los mismos de hace dos
  semanas— y Centrolab para eco doppler venoso); no encontré un competidor nuevo. Antes de proponer comprobé
  en el código el estado de las 10 propuestas pendientes: confirmé con grep que W51-1 (insuficiencia-venosa.html:
  Dr. Puerta Rojas, pregunta '¿Dónde...Medellín?' y FAQ coincidente) ya quedó implementada por completo por la
  revisión SEO del 20-dic (commit `cd21dc4`), sin que nadie la marcara `hecha` — lo dejo anotado para que Laura
  la cierre, no me corresponde marcarla yo. Repasé también, pregunta por pregunta con un script, que las otras
  4 páginas vasculares (`vascular.html`, `varices-medellin.html`, `escleroterapia-medellin.html`,
  `eco-doppler-venoso-medellin.html`) tienen su FAQ visible y su `FAQPage` idénticos palabra por palabra: nada
  que proponer ahí. W47-1 (`aggregateRating`) y W47-2 (horario/`openingHours`) llevan 35 días en `propuesta` sin
  ningún avance —confirmé hoy con grep que ninguno de los dos campos existe en ningún archivo del sitio—, así
  que las marqué `caducada` con una nota cada una; ambas siguen teniendo sentido, solo caduca el plazo de
  repetirlas. Las demás 8 pendientes (W48-1, W48-2, W49-1, W49-2, W50-1, W50-2, W51-1 ya resuelta, W51-2) llevan
  menos de un mes: ninguna repetida. Buscando huecos nuevos evité la trampa de inventar relleno: encontré que
  `clinica-varices-medellin.html` —página nueva creada el 15-dic-2026 (commit `c0d43e0`), con el mismo patrón
  de 'cómo elegir dónde tratarte' que ya usa `clinica-lipedema-medellin.html`— está enlazada hoy solo desde
  `varices-medellin.html`, `dr-jose-david-puerta-rojas.html` e `index.html`, pero tiene CERO enlaces desde sus
  4 páginas hermanas del racimo vascular (`vascular.html`, `escleroterapia-medellin.html`,
  `eco-doppler-venoso-medellin.html`, `insuficiencia-venosa.html`); comparé con grep que su página gemela del
  racimo lipedema sí está enlazada desde sus 3 hermanas. De ahí salió W52-1, que solo replica 4 veces un enlace
  que ya existe y ya funciona en el sitio. No encontré, verificable y sin inventar nada, una segunda propuesta
  igual de concreta esta semana, así que, siguiendo el manual ('más que eso no se ejecuta y se convierte en
  ruido'), dejé esta semana en 1 propuesta nueva en vez de forzar una segunda floja.
  Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
- **2026-12-28 · 1 propuesta nueva (W53-1) + 2 propuestas caducadas (W48-1, W48-2).** Repetí las 5 búsquedas
  objetivo en Google: Seravena sigue sin aparecer en ninguna; panorama igual a las semanas anteriores (Doctoralia
  domina las 5 con perfiles individuales de cirujanos vasculares/flebólogos en El Poblado, El Tesoro y otras
  zonas, varios con precio de consulta publicado; Centrolab para eco doppler venoso); no encontré un competidor
  nuevo que no hubiera visto ya en semanas anteriores. Antes de proponer comprobé en el código el estado de las
  10 propuestas pendientes (W48-1 pregunta 'flebólogo' en el FAQ, W48-2 'médico vascular Medellín', W49-1
  Search Console/.html duplicado, W49-2 credenciales del Dr. Puerta Rojas, W50-1 test-várices, W50-2 video eco
  doppler, W51-2 enlace a opiniones de Doctoralia, W52-1 enlaces a clinica-varices-medellin.html): ninguna
  completa. W48-1 y W48-2 (23-nov) llevan 35 días en `propuesta` sin aprobarse, así que las marqué `caducada`
  con una nota cada una: W48-1 sin ningún avance (confirmé con grep que 'flebólogo' sigue sin aparecer en
  ninguna de las preguntas frecuentes de `vascular.html` ni `varices-medellin.html`); W48-2 con avance parcial
  —apareció una pregunta frecuente y un H2 nuevos que logran lo mismo con otras palabras— pero la meta
  description de `vascular.html` sigue sin la frase. Buscando huecos nuevos y verificables, comparé con grep y
  con un script de conteo de palabras las 5 páginas del racimo vascular entre sí: `insuficiencia-venosa.html`
  —una de las 5 búsquedas de la misión— tiene solo ~1.112 palabras frente a 2.300-2.500 de sus 4 páginas
  hermanas, 0 coincidencias de `"citation"` y de la sección 'Lo que dice la evidencia' (sus 4 hermanas tienen
  1 y 2 respectivamente), solo 1 enlace a `blog/` (sus hermanas tienen entre 15 y 40) y ningún desplegable
  `#todos-los-articulos`. Confirmé en `registro-seo-semanal.md` que la 'Ronda 2 de SEO innovador' del
  30-nov-2026 añadió justo esa sección y ese desplegable a 'lipedema, varices-medellin, escleroterapia-medellin,
  eco-doppler-venoso-medellin, vascular' —cinco páginas, sin `insuficiencia-venosa`—, y que `mapa-palabras.md`
  ya registra el síntoma: esa búsqueda solo trae 2 apariciones en 90 días, posición 68, 'por escleroterapia, no
  por su búsqueda'. De paso encontré que `insuficiencia-venosa.html` es la única de las 6 páginas pilar con
  `areaServed` como string plano en vez de array `City`/`State`. De ahí salió W53-1, que junta los tres
  arreglos de esa sola página. No encontré, verificable y sin inventar nada, una segunda propuesta igual de
  concreta esta semana, así que dejé esta semana en 1 propuesta nueva en vez de forzar una segunda floja.
  Aviso a Laura: nota en GitHub con etiqueta `propuestas`.
