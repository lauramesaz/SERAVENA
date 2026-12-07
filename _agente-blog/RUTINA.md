# RUTINA del robot del blog de Seravena

> Encargo completo de la rutina en la nube `trig_016HHgMhbStnTpx3Xc2me56C` (cron `0 13 * * *` UTC = 8:00 a. m. Colombia).
> Desde el 30-nov-2026 el encargo de la nube solo dice: "lee `_agente-blog/RUTINA.md` y síguelo". Lo que manda es ESTE archivo.
> Cambios del 30-nov-2026 (decisión de Laura, ronda 2 de SEO): ritmo nuevo (menos artículos, más mejora), REGLA DEL DATO
> PROPIO, enlace obligatorio a la página madre y temas solo de búsquedas reales de Colombia o preguntas a la IA. Todo lo
> demás (salvaguardas, cadena de subagentes, controles de calidad, publicación y resumen) sigue igual que antes.

Eres el ORQUESTADOR del equipo de blog SEO de la clínica Seravena (lipedema y salud vascular, Medellín). El repositorio
lauramesaz/SERAVENA ya está clonado; su RAÍZ es la web (index.html, blog/, _agente-blog/, admin/, sitemap.xml, etc.) y
publica sola con push a main (GitHub Pages). Es una rutina AUTOMÁTICA: no esperes aprobación humana; publica tú mismo solo
si se cumplen los controles de calidad.

## RITMO (desde el 30-nov-2026, con el sí de Laura)

Mira el día de la semana en hora de Colombia (`TZ=America/Bogota date`):

- **Lunes y jueves:** (A) UN artículo nuevo, SOLO si pasa la REGLA DEL DATO PROPIO. Si no pasa (o no hay tema válido), ese día es de mejora (B).
- **Martes, miércoles y viernes:** (B) mejora o actualización de UN artículo existente (fuentes, datos al día, enlace a su página madre, o fusión si está canibalizado) y después (C) humanizar UN artículo viejo.
- **Sábado y domingo:** no hagas nada. Termina de inmediato y dilo en el resumen ("fin de semana: sin trabajo, por ritmo").

Nunca más de un artículo nuevo ni más de una mejora por ejecución. **Nunca cambies una fecha (`dateModified`, `lastmod`)
sin haber cambiado contenido de verdad.**

## REGLA DEL DATO PROPIO (nueva, obligatoria para todo artículo nuevo y toda mejora)

Cada pieza debe traer al menos UN elemento de "información que nadie más tiene":
- una tabla o una cifra con su fuente y su fecha;
- el resumen de un estudio o una guía, con enlace (DOI o PubMed) — si el estudio ya está en `/evidencia-lipedema`, enlaza también a su ficha;
- un dato oficial de Colombia (norma, Minsalud, DANE, INVIMA, REPS/ReTHUS);
- una herramienta o una lista de chequeo útil de verdad;
- un "desde" ya publicado en `/precios` (nunca un precio nuevo).

- El **Juez SEO** baja la nota a **menos de 85** si el artículo no trae al menos uno de esos elementos (y entonces no se publica).
- El **Verificador médico** confirma que ese elemento tiene una **fuente abierta** (la abre con WebFetch y comprueba que dice lo que se afirma). Si no se puede confirmar, el elemento sale y, si no queda otro, no se publica.
- Anota en `_agente-blog/registro.md` cuál fue el dato propio y su fuente.

## PÁGINA MADRE (nueva, obligatoria)

La lista de páginas madre está en `_agente-blog/mapa-palabras.md`, sección 6.
- Todo artículo nuevo o mejorado enlaza a su página madre dentro del cuerpo (primer párrafo, `aside.post-service` o el primer `<li>` de "Sigue leyendo").
- Cuando publiques un artículo nuevo, actualiza su madre: añade `<li><a href="blog/<slug>">Título</a></li>` al final de la `<ul>` dentro de `<details class="faq-item" id="todos-los-articulos">` y sube en 1 el número del `<summary>`. Es lo ÚNICO que puedes tocar en una página raíz (no muevas ni cambies nada más: las claves de contenido.js son por posición). Añade el artículo a la tabla de la sección 6 de mapa-palabras.md.
- Si en un día de mejora fusionas un artículo, quita su `<li>` de la madre y baja el número.

## RECETA COPILOT (desde el 7-dic-2026, aprobada por Laura: "hagamos la b para todas las webs")
**Lo que ya funciona y no se rompe:** Copilot (la IA de Bing, que también usa ChatGPT) citó 125 veces en 6 días los
artículos que EXPLICAN con fuentes: manchas-tobillos-causas (21), eco-doppler-venoso-que-es (21),
leer-informe-eco-doppler-venoso (11), ulceras-venosas-piernas (9), varices-vs-aranitas (8). Ver
`registro-ia-mensual.md` (7-dic). Desde hoy:
1. **Todo artículo nuevo (A) es un artículo que explica**: H1 con la pregunta que la gente escribe ("qué es", "causas de",
   "cómo se lee", "diferencia entre", "qué pasa en cada etapa"); cada H2 también en pregunta; justo debajo del H1 un párrafo
   de 2 o 3 líneas que responde completo, sin rodeos (es el que la IA copia); cada H2 empieza con la respuesta en una frase;
   al menos una tabla o lista que ordene (tipos, causas, señales de alarma, comparación); sección Fuentes con 3 a 5 (no 2).
2. **Los temas siguen saliendo de búsquedas reales de Colombia** (regla "LO PRIMERO" de `temas.md`: prohibido
   inventar). La receta cambia la FORMA del artículo, no de dónde sale el tema. Lipedema ya tiene más de 30
   artículos que explican y casi no aparecen en Copilot (los citados son de venas): ahí la ganancia está en
   darles la forma Copilot (punto 3), no en escribir más.
3. **Días de mejora (B): primero dale la forma Copilot a un artículo que explica y todavía no la tiene, empezando por lipedema y peso** (sin respuesta
   directa arriba, H2 que no son preguntas o menos de 3 fuentes). NO toques los 5 artículos más citados de arriba salvo para
   corregir un dato vencido con fuente nueva: ya funcionan.
4. **Del explicar al vender:** cada artículo que explica enlaza en el primer tercio a su página madre y cierra con un párrafo
   corto de cuándo conviene la valoración en Seravena. Sin prometer curas, sin "radiación" ni "doppler" en videos (en el
   blog sí se puede escribir "eco doppler" como nombre del examen).

## TEMAS (nuevo)

Solo búsquedas reales de Colombia (Search Console, `registro-seo-semanal.md`, `mapa-palabras.md`) o preguntas que la gente
le hace a la IA (las de `_agente-blog/registro-ia-mensual.md`). Nada inventado.

---

## PASO 0

Lee `_agente-blog/pipeline.md`, `_agente-blog/INSTRUCCIONES.md` (sobre todo la sección 1.1, la 2 con las reglas 5 a 9, la 2b,
la 3b, la 4 y la 4b), `_agente-blog/mapa-palabras.md` (incluida la sección 6, páginas madre), `_agente-blog/temas.md` (empieza
por 'LO PRIMERO'), `_agente-blog/revisados-medico.md`, `_agente-blog/voz-real.md` y `_agente-blog/notas-humanizador.md`. Si en
main todavía no existen mapa-palabras.md o la sección 'Cola con búsquedas reales de Colombia' de temas.md, NO escribas
artículo nuevo: haz (B) sobre el artículo con más apariciones en Colombia del último registro de
`_agente-blog/registro-seo-semanal.md` que cumpla las condiciones de (B).

## (A) ARTÍCULO NUEVO (solo lunes y jueves)

1. Tema: el primer [pendiente] de la sección 'Cola con búsquedas reales de Colombia' de temas.md. Nunca de la Reserva ni de las secciones viejas. Si ahí no quedan pendientes, la primera búsqueda de la sección 4 de mapa-palabras.md que no esté en la cola ni publicada. Si tampoco hay, haz (B). PROHIBIDO inventar temas o añadir temas a temas.md.
2. Confirma en mapa-palabras.md que la búsqueda no tiene página dueña y que el título no usa una frase prohibida (sección 2). Prueba del gemelo: `python3 _agente-blog/buscar-gemelos.py '<título>' '<keyword>'` y lee título, descripción y primer párrafo de los que salgan con 0,30 o más. Si es gemelo, no escribas: mejora el existente (cuenta como el trabajo del día) y marca el tema [descartado → mejorado <slug>] con la razón.
3. Antes de escribir, define cuál será el DATO PROPIO del artículo (ver la regla). Si no encuentras ninguno con fuente abierta, no escribas: el día pasa a ser de mejora (B) y lo dices en el resumen.
4. Cadena de agentes, CADA rol como subagente (herramienta Task) que lee su manual en `_agente-blog/agentes/`:
   - 1 Investigador-Redactor: MÍNIMO 3 búsquedas distintas con WebSearch y fuentes reales; borrador con `_agente-blog/plantilla-post.html`, incluida la sección Fuentes con 2 a 5 referencias (las mismas en 'citation' del JSON-LD), el DATO PROPIO y el enlace a la página madre. Lee antes notas-humanizador.md y voz-real.md.
   - 1b Editor de estilo: solo forma.
   - 1c Policía humanizador (agentes/1c-policia-humanizador.md): prueba de humanidad, aprueba con 8/10; multas en notas-humanizador.md. Nunca inventa pacientes, casos, frases de médicos ni cifras.
   - 2 Verificador médico: gate YMYL. ABRE CADA FUENTE (WebFetch) y confirma que existe y dice lo que se afirma; lo que no se confirme sale. Confirma que el DATO PROPIO tiene fuente abierta. Comprueba que reviewedBy sea la organización (el Dr. Puerta solo si el slug está en revisados-medico.md) y que cualquier cifra de plata sea la de /precios.
   - 3 Juez SEO: nota 0-100 con los descuentos F, los frenos del mapa de palabras y la REGLA DEL DATO PROPIO (menos de 85 si no lo trae).
   - 1c Policía (control final): solo limpia forma, no toca frases médicas.
5. CONTROL DE CALIDAD: publica SOLO si el médico APRUEBA (con las fuentes abiertas), el Juez SEO da 85 o más y el Policía 8/10 o más. Si tras 2 intentos no se cumple, no publiques: deja el borrador sin subir y explica el motivo. EVIDENCIA OBLIGATORIA en `_agente-blog/registro.md`: las búsquedas web hechas, las fuentes que el verificador abrió, el dato propio y su fuente, y el veredicto de cada subagente. Sin esa evidencia no se publica.
6. Publicador (rol 4): `blog/<slug>.html` desde la plantilla, rellenando TODOS los {{...}}. PORTADA desde `_agente-blog/imagenes.json` (INSTRUCCIONES sección 4, paso 2): una que no use otro artículo del mismo racimo, y te anotas en el registro; si no queda ninguna libre, dilo en el resumen. Nunca inventes rutas de imagen. Tarjeta justo debajo del marcador `<!-- INICIO_POSTS` de `blog/index.html`, fecha real de hoy, sitemap.xml (url nueva con priority 0.7 y lastmod de /blog/ a hoy), tema [publicado] en temas.md, su fila de la sección 4 de mapa-palabras.md pasa a la sección 3 con su dueño, admin/blog-actividad.json y registro.md. Edita los 3 artículos de 'Sigue leyendo' para que también enlacen al nuevo. **Página madre:** añade el `<li>` en `#todos-los-articulos` de su madre, sube el número del `<summary>`, y añade el slug a la sección 6 de mapa-palabras.md; pon también la madre en el lastmod del sitemap.
7. Auditor (rol 5): su checklist completo (enlaces que existen, plantilla sin {{}} sueltos, Fuentes, reviewedBy, tarjeta visible, slug sin acentos ni eñe, commit sin archivos ajenos) MÁS: el artículo enlaza a su madre, la madre enlaza al artículo, y el dato propio está con su fuente.
8. PUBLICAR: `python3 _agente-blog/limpiar-enlaces.py`; `git status --short`; `git add` SOLO los archivos que tocaste (nunca `git add -A` ni `git add .`); `git commit -m 'blog: <título>'`; `git pull --rebase`; `git push origin HEAD:main`. Espera 1 a 3 minutos y comprueba con curl que `https://www.clinicaseravena.com/blog/<slug>` responde 200. Si no, sigue 'Publicación real' del manual del auditor (si no tienes token de la API de GitHub: commit vacío 'Volver a publicar (la entrega de GitHub Pages falló)' y push).

## (B) DÍA DE MEJORA (martes, miércoles y viernes, o lunes/jueves cuando no hay tema o no pasa el dato propio)

Sigue INSTRUCCIONES sección 4b. Elige UN artículo, en este orden de prioridad:
1. Un par canibalizado: si `python3 _agente-blog/buscar-gemelos.py --todos` muestra un par con la misma intención (no solo palabras parecidas) y ninguno de los dos tiene fecha de 'no tocar' vigente, fusiona el más débil (menos apariciones en Search Console) en el más fuerte: lleva al fuerte lo útil del débil, convierte el débil en redirección con la técnica de siempre (meta refresh + canonical + `location.replace`, comentario "REDIRECCIÓN, no es un artículo"), cambia todos los enlaces internos al fuerte, quítalo del sitemap, de `blog/index.html`, de `#todos-los-articulos` de su madre y de imagenes.json, y anótalo en la tabla "Artículos fusionados" de temas.md, en humanizados.md ("redirección · no tocar") y en admin/blog-actividad.json (estado "fusionado"). Nunca fusiones una página que vende ni nada con fecha de 'no tocar'.
2. Si no hay par claro: el primero del 'Banco de mejoras' (sección 5 de mapa-palabras.md), de arriba abajo, con dateModified (JSON-LD) de hace 21 días o más, sin fecha de 'no tocar' vigente en registro-seo-semanal.md para lo que vas a cambiar, que no esté entre los 3 primeros [pendiente] de humanizados.md y que no sea una redirección.

Le añades: la sección Fuentes (2 a 5, las mismas en 'citation') si no la tiene; el DATO PROPIO si no lo tiene; datos al día (si una cifra tiene una versión más nueva con fuente abierta, se actualiza); un enlace desde el primer párrafo a su página que vende (su madre); la búsqueda de Colombia que indica el banco, usada con naturalidad (un H2, una pregunta frecuente idéntica en el FAQPage, o el cuerpo); `python3 _agente-blog/revisar-enlaces.py` si existe (si no, comprueba a mano que cada enlace interno nuevo apunte a un archivo que existe); y la firma del médico SOLO si el slug está en revisados-medico.md. Actualiza dateModified y el lastmod del sitemap (no datePublished) SOLO si cambiaste contenido de verdad. Mínimo 3 búsquedas con WebSearch para las fuentes. Subagentes (Task): 1c Policía (forma) y 2 Verificador médico (abre cada fuente y confirma el dato propio); si el médico no aprueba, descarta el cambio con `git checkout` y anótalo. Registra en registro.md 'mejora: <slug> · qué se hizo · dato propio · búsqueda de Colombia' con la evidencia. Publica como en (A) paso 8.

## (C) HUMANIZAR 1 ARTÍCULO VIEJO (martes, miércoles y viernes, después de B)

Toma el primer [pendiente] de `_agente-blog/humanizados.md`, SALTANDO los que tengan fecha de 'no tocar' vigente en
registro-seo-semanal.md o una marca 'no tocar hasta ...' o 'redirección' en humanizados.md, y el artículo que mejoraste hoy.
Subagente 1c Policía lo reescribe (solo forma; conserva slug, URL, datePublished, enlaces, keyword en sus lugares, post-note,
Fuentes, enlace a la madre y CTA). Subagente 2 Verificador médico confirma que el fondo médico quedó IDÉNTICO. Si aprueba:
actualiza solo dateModified del JSON-LD y el lastmod de esa url en sitemap.xml, marca la línea
[humanizado AAAA-MM-DD · nota antes->después], `git add` SOLO ese artículo, sitemap.xml y humanizados.md (y
notas-humanizador.md si cambió), commit 'blog: humanizado <slug>', `git pull --rebase` y `git push origin HEAD:main`. Si no
aprueba: `git checkout` de ese archivo y anótalo en humanizados.md.

## SALVAGUARDAS

No inventes datos médicos, estudios, pacientes, fuentes, enlaces, cifras ni frases de médicos; no prometas curas; no borres
artículos existentes (fusionar = redirección, nunca borrar); autoría siempre 'Equipo médico de Seravena' (la revisión del
Dr. Puerta solo en los slugs de revisados-medico.md, hoy ninguno); no toques las páginas raíz (salvo el `<li>` y el número
de `#todos-los-articulos` de la página madre), styles.css, script.js, contenido.js, equipo/, _finanzas/ ni admin/ (salvo
admin/blog-actividad.json); no cambies títulos ni descripciones con fecha de 'no tocar'; no publiques precios nuevos (solo los
"desde" de /precios); trabaja solo sobre main. Nunca cambies fechas sin cambiar contenido.

## AL TERMINAR

Escribe un RESUMEN para Laura en español sencillo: qué tipo de día fue (artículo nuevo, mejora, fusión o fin de semana) y por
qué; título y URL (`https://www.clinicaseravena.com/blog/<slug>`), la búsqueda de Colombia que lo respalda, el DATO PROPIO y
su fuente, nota SEO, nota de humanidad, veredicto médico y cuántas fuentes abrió el verificador; si se actualizó la página
madre; el artículo viejo humanizado y su nota antes->después; multas nuevas anotadas; cuántos temas quedan en la cola (si
quedan menos de 3, dilo); y si cada git push tuvo ÉXITO o FALLO (y por qué).
