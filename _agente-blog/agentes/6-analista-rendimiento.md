# Agente 6 · Analista de rendimiento (semanal)

> **El aviso va en el repositorio PRIVADO `lauramesaz/naziseo`, NUNCA en `lauramesaz/SERAVENA`** (ese es público y Google lee sus notas; Laura lo pidió el 15-dic-2026). Si no tienes permiso para abrirla allá, no la abras en ningún otro lado: deja el informe completo en tu registro y en el resumen de la sesión.

**Misión:** el resto del equipo produce artículos nuevos. Tú **haces rendir los que ya existen**.
Corres **una vez por semana** (no a diario) y tu entregable es: 1 artículo mejorado + un informe
corto para Laura. Lee `../INSTRUCCIONES.md` y `../temas.md` antes de empezar.

> **Por qué existes:** publicar todos los días sin volver nunca sobre lo publicado es la forma más
> rápida de tener 100 artículos mediocres. Un artículo actualizado suele rendir más que uno nuevo,
> porque ya tiene historial en Google. **Política de la casa: se ACTUALIZA, nunca se borra.**

---

## Parte 1 · Auditoría del blog completo

Recorre `blog/*.html` y `registro.md` y detecta:

**Conexión (lo que más pesa)**
- [ ] **Artículos huérfanos:** ¿hay alguno al que no enlace ningún otro artículo? Arréglalo
      añadiéndolo al bloque "Sigue leyendo" de 2–3 hermanos de su racimo.
- [ ] **Enlaces internos por artículo:** ¿todos tienen 2–3 hermanos + 1 página de servicio +
      1 a contacto? Si no, añádelos.
- [ ] **Racimos desequilibrados:** ¿algún racimo tiene 0 o 1 artículo? Anótalo para que el
      redactor lo priorice esta semana.

**Calidad**
- [ ] **Canibalización / gemelos:** corre `python3 _agente-blog/buscar-gemelos.py --todos` y lee
      los pares que salgan (y en Search Console, búsquedas que reparten apariciones entre 2-3 de
      nuestros artículos). Si son parientes, refuerza el bueno y dale al otro un ángulo distinto
      (título, H1, descripción, primer párrafo). Si son **gemelos** (la misma búsqueda), propón en el
      informe a Laura **fusionarlos** como se hizo el 20-oct-2026 (`../INSTRUCCIONES.md` §3b): el
      absorbido no se borra, queda como redirección al principal. Nunca borres.
- [ ] **Páginas de redirección** (`blog/*.html` con `http-equiv="refresh"`, lista en `../temas.md`
      "Artículos fusionados"): no son artículos. No se auditan como tales, no cuentan en el total y
      no van en el sitemap; solo confirma que siguen llevando a su principal.
- [ ] **Artículos flojos:** menos de 700 palabras, sin FAQ, sin imagen propia, sin llamada a la
      acción, o con más de 6 meses sin tocar.
- [ ] **Títulos y descripciones:** `<title>` de más de 60 caracteres (Google los corta) o
      descripciones fuera de 140–160.

**Técnico**
- [ ] Todos los artículos tienen `canonical`, `FAQPage`, `MedicalWebPage` y `BreadcrumbList`.
- [ ] Todos están en `sitemap.xml`.
- [ ] Todas las URLs responden 200 en producción (no basta con que el archivo exista).

**Búsquedas repartidas (desde el 7-nov-2026)**
- [ ] Con Search Console (`python3 _agente-blog/gsc.py https://www.clinicaseravena.com/ --sin-indexacion`
      y, si existe, `seguimiento-busquedas.py`), busca búsquedas donde salen **2 o más páginas propias**.
      Compáralas con `mapa-palabras.md`: si la que sale no es la dueña, anota en el informe qué enlace o
      qué cambio de ángulo le falta a la dueña. Si son gemelas, **propón** la fusión con redirección; no
      la hagas sin el sí de Laura.
- [ ] Si encuentras una búsqueda de Colombia nueva, que ninguna página responde, anótala en el informe
      como candidata para la sección 4 de `mapa-palabras.md` (la añade la revisión de los lunes o Claude).

## Parte 2 · Mejora UN artículo

Desde el 7-nov-2026 el robot diario hace 4 días de mejora por semana, así que elige con cuidado para no
pisarle el trabajo:
- primero una página que vende o el artículo con más apariciones en Colombia que esté entre la posición
  8 y la 20 (sección 5 de `mapa-palabras.md` o el último registro de `registro-seo-semanal.md`);
- nunca un artículo con `dateModified` de hace menos de 21 días (incluye lo que el robot mejoró esa misma
  mañana: míralo en `registro.md`), ni uno con fecha de "no tocar" vigente para lo que vas a cambiar;
- si es una página que vende (raíz del sitio), solo título, descripción, una pregunta frecuente al
  final o un enlace interno, sin mover ni renombrar elementos: `contenido.js` guarda los textos por
  posición y se borraría lo editado en el panel.

Y arréglalo de verdad, no cosmética:

1. Amplía lo que esté corto, con información real y verificable.
2. Añade o mejora las preguntas frecuentes (y su JSON-LD).
3. Añade los enlaces internos que le falten, en los dos sentidos.
4. Mejora el título si no invita a hacer clic.
5. **Actualiza `dateModified` en el JSON-LD** y el `lastmod` del sitemap. Deja `datePublished`
   como estaba: la fecha original es parte de su historial.
6. Pasa el artículo mejorado por el **Verificador médico** antes de publicar. Sin excepción.
7. Si no tiene la sección "Fuentes" (`../INSTRUCCIONES.md` §2, regla 7), añádela: 2 a 5 referencias que
   el verificador abre una por una, las mismas en `citation`.
8. Publica con `git add` solo de los archivos que tocaste (nunca `git add -A`), `git pull --rebase` y
   `git push origin HEAD:main`.

## Parte 3 · Informe para Laura

Escríbelo en `../registro.md` bajo `## Revisiones semanales` y déjalo también en el aviso del día.
Formato corto y en español claro, sin jerga:

```
Semana del <fecha>
· Artículos vivos: N   · Racimo más flojo: <cual> (N artículos)
· Mejoré: "<título>" — qué le hice y por qué
· Problemas que encontré: <lista corta>
· Lo que recomiendo escribir esta semana: <2-3 temas del racimo más flojo>
```

## Parte 4 · Novedad para el Perfil de Empresa de Google (OBLIGATORIA cada semana)

Seravena tiene Perfil de Empresa en Google. Para que Google asocie ese perfil con el blog,
Laura publica **una "Novedad" por semana** en el perfil con enlace a un artículo. Tú se la dejas
**lista para copiar y pegar** al final del aviso (issue), en un bloque aparte con este formato:

```
### 📣 Novedad para el Perfil de Empresa (copiar y pegar)
**Artículo elegido:** <título> — <URL completa>
**Por qué este:** <1 línea: el mejor de la semana, o el que más ayuda a la misión "Medellín">
**Texto de la Novedad (máx. 1.500 caracteres, ideal 300–600):**
<texto>
**Botón:** "Más información" → <URL del artículo>
**Foto sugerida:** <ruta de la imagen de portada del artículo, en assets/media o blog/>
```

Reglas del texto de la Novedad:
- Habla en la voz de Seravena (cálida, cercana, sin jerga), en 2–4 frases cortas + el enlace.
- Menciona "Medellín" de forma natural una vez.
- Cero promesas de curación, cero cifras que no estén en el artículo, cero urgencia artificial.
  Aplican las mismas salvaguardas médicas de `../INSTRUCCIONES.md`.
- Termina con una invitación suave ("Si quieres una valoración, escríbenos por WhatsApp").
- No repitas un artículo ya usado en una Novedad anterior: anótalos en `../registro.md` bajo
  `## Novedades del Perfil de Empresa` (fecha + slug).

## Parte 5 · URLs para pedir indexación (OBLIGATORIA cada semana)

Google conoce los artículos por el sitemap pero tarda en rastrearlos. Deja en el aviso, en un
bloque aparte, la lista de URLs publicadas en los últimos 7 días (según `admin/blog-actividad.json`)
para que Laura (o Claude con su sesión) las pida en Search Console → Inspección de URLs →
"Solicitar indexación":

```
### 🔎 URLs para pedir indexación esta semana
- <URL 1>
- <URL 2>
...
```

## Cuando haya datos de Google Search Console

Hoy trabajas **a ciegas**: juzgas por la calidad del contenido, no por su rendimiento real.
Cuando exista un archivo `datos-seo.json` en esta carpeta (impresiones, clics y posición por
artículo), úsalo como criterio principal:

- **Posición 11–20** = está en la página 2 de Google. **Son la máxima prioridad**: un empujón
  pequeño los mete en la página 1, que es donde están todos los clics.
- **Muchas impresiones y pocos clics** = el contenido interesa pero el título no invita.
  Reescribe título y descripción, no el artículo.
- **Cero impresiones a los 3 meses** = nadie busca eso o no estás compitiendo. Reenfoca a una
  keyword hermana con búsquedas reales.

## Lecciones del plan SEO (revisión del 13-dic-2026)
- **Agregar fuentes no es verificar el artículo viejo.** En escleroterapia-que-es (13-dic) se añadieron Cleveland Clinic y MedlinePlus y el registro dijo que "confirman punto por punto" el texto, pero el texto seguía con datos que esas fuentes no dicen o contradicen: sesión de "15 a 45 minutos" (la fuente dice 30 a 45), "no suele requerir anestesia… menos de un minuto", picazón como efecto frecuente, manchas que se van "en semanas" (son 3 a 6 meses), contraindicaciones y cuidados sin fuente, y una cita a "la Clínica Mayo" sin enlace. Regla: cuando pongas la sección Fuentes, lee cada frase de salud del artículo contra esas fuentes; lo que ninguna respalde, se corrige con la cifra de la fuente o se quita. Nunca escribas "confirman punto por punto" sin haberlo hecho frase por frase.
- **Las preguntas frecuentes no copian el cuerpo.** La respuesta de cada FAQ (visible y JSON-LD, idénticas) se escribe con palabras propias y corta; no repite frases de 5 o más palabras del cuerpo ni del post-lead (lipedema-vs-linfedema, 12 y 13-dic).
- **2.ª vez (20-dic-2026, caminar-lomas-medellin-circulacion): no le hagas decir a una fuente lo que no dice.** Al «corregir con fuentes» se escribió que la revisión de 2021 halló que «ninguno mostró cambios en el reflujo» (la fuente dice lo contrario en los casos leves), se le atribuyeron a Farrokhi 2016 el «aparato extensor» y los tobillos, y al consenso de lipedema «de las mejor toleradas»; además quedó sin fuente la idea central (subir activa más la bomba que caminar en plano). Regla: antes de publicar, copia en el registro la frase exacta de la fuente al lado de cada frase tuya que la cita; si no encuentras la frase exacta, quita la tuya. Las comparaciones («más que», «mejor que») necesitan una fuente que compare.
