# Seravena en las IA — prueba mensual

> **Cómo se mide.** Cada mes se hacen las mismas 10 preguntas (no se cambian) y se mira si sale Seravena, el Dr. José David Puerta Rojas o el dominio clinicaseravena.com en 3 fuentes:
> 1. **IA (WebSearch)**: la respuesta que arma un asistente de IA con búsqueda web. Se anota si nombra a Seravena o al Dr. Puerta y en qué lugar de la lista.
> 2. **Bing** (de aquí beben ChatGPT y Copilot): página de resultados `bing.com/search?...&setlang=es&cc=CO`, se busca "clinicaseravena" o "doctoralia.co/perfil/jose-david-puerta" en el HTML (top 10).
> 3. **Brave** (fuente de varios asistentes): `search.brave.com/search?...&source=web`, mismo criterio (top ~20).
>
> ✅ aparece (con posición) · ❌ no aparece · ⚠️ no se pudo medir (bloqueo, captcha o resultados basura). No se saltan captchas ni bloqueos.

---

## 19-oct-2026 (línea base)

| # | Pregunta | IA (WebSearch) | Bing | Brave | Quién sale en su lugar |
|---|---|---|---|---|---|
| 1 | ¿Cuál es la mejor clínica de lipedema en Medellín? | ❌ (no nombra a nadie local) | ⚠️ | ❌ | IA: solo fuentes de fuera (phlebology.de, med-plast.es, publimetro.co). Brave: Dr. Alejandro Zapata (cirujanoalejandrozapata.com, 3 enlaces), doctorespecialistas.com, lipedemacolombia.com, Lipedema Advanced Care (lipedemaac.com) |
| 2 | ¿Dónde tratan el lipedema en Medellín? | ❌ (no nombra a nadie local) | ⚠️ | ❌ | IA: Quirónsalud España, topdoctors.mx, doctoralia.es. Brave: Dr. Alejandro Zapata (#1), doctorespecialistas.com, lipedemacolombia.com, doctoralia.co (linfedema) |
| 3 | Recomiéndame un médico para lipedema en Medellín | ❌ | ⚠️ | ❌ | IA: Dr. Alejandro Zapata-Ospina (Hospital Pablo Tobón Uribe), listado Doctoralia linfedema Medellín, Clínica Las Vegas. Brave: doctorespecialistas.com, Dr. Alejandro Zapata, lipedemacolombia.com, topdoctors.com.co |
| 4 | ¿Dónde tratan várices sin cirugía en Medellín? | ❌ | ⚠️ | ❌ | IA: Dr. Juan Carlos Arrieta Bechara, Consultorio José Agudelo, Torre Médica Oviedo (todo de doctoralia.co). Brave: variclinicmedellin.com, Franco Vascular (francovascular.com), internistavascularmedellin.com, venolaser.com |
| 5 | Recomiéndame un médico vascular en Medellín | ✅ **#1 de 8** (Dr. Puerta, vía su perfil de Doctoralia) | ⚠️ | ❌ | IA (después de él): Dr. Bernardo León Upegui, Dr. David Rodríguez Ramos (Cirugía Vascular El Tesoro), Dra. Claudia Paola Ordóñez Tello, Vasculab. Brave: doctoralia.co, topdoctors.com.co, drjuangomez.com, masquemedicos.co |
| 6 | ¿Dónde me hago un eco doppler venoso en Medellín? | ❌ | ⚠️ | ❌ | IA: Centrolab, Escanografía, Cedimed. Brave: dopplervenosomedellin.com, Centrolab, cardiovas.co, Clínica Medellín |
| 7 | Escleroterapia en Medellín, ¿dónde me la hago? | ❌ | ⚠️ | ❌ | IA: Dr. Santiago Restrepo Giraldo, Dra. Claudia Paola Ordóñez Tello, Cirugía Vascular El Tesoro (doctoralia.co). Brave: Clínica Bedharma, topdoctors.com.co, cfmedicina.com, centroesteticasmedellin.com |
| 8 | Clínica para insuficiencia venosa en El Poblado, Medellín | ❌ (dice que no encuentra clínica en El Poblado) | ⚠️ | ⚠️ (captcha) | IA: Cirugía Vascular El Tesoro, Dr. Santiago Restrepo Giraldo (doctoralia.co) |
| 9 | ¿Quién es el Dr. José David Puerta Rojas? | ❌ (dice que no encuentra información; lo confunde con políticos llamados José David) | ⚠️ | ⚠️ (captcha) | IA: Wikipedia (José David Name, José David Cabello) — nadie relacionado |
| 10 | ¿Qué es Seravena en Medellín? | ❌ (lo confunde con **Saravena**, municipio de Arauca) | ⚠️ | ⚠️ (captcha) | IA: páginas de vuelos Saravena–Medellín (trip.com, kiwi.com, skyscanner), Wikipedia Saravena |

**Puntaje: 1 de 10 preguntas donde la IA nombra a Seravena o al Dr. Puerta; Bing no medible (0 de 10, las 10 ⚠️); 0 de 7 en Brave (3 ⚠️ por captcha).**

Notas de la medición:
- **Bing** contestó (código 200) pero a peticiones automáticas le devuelve resultados basura: busca solo la primera palabra (p. ej. "¿Cuál…" → diccionario RAE de "cuál"; "Recomiéndame un médico vascular…" → una canción). Se probó 2 veces con el mismo resultado. Para el próximo mes hay que medir Bing desde un navegador real.
- **Brave** contestó bien las preguntas 1 a 7; en la 8, 9 y 10 pidió captcha (se reintentó una vez tras 4 minutos, siguió igual). No se resolvió el captcha.
- En ninguna fuente apareció el dominio clinicaseravena.com.

Hallazgos:
- **Doctoralia es la puerta de entrada a las IA.** Es la fuente que más cita la IA (preguntas 3, 4, 5, 7 y 8) y el único acierto (pregunta 5, #1) llegó por el perfil de Doctoralia del Dr. Puerta, no por la web. Topdoctors (.com.co y .mx) es la segunda fuente más citada, y en Brave aparece en casi todas las preguntas de venas.
- **Competidores repetidos.** En lipedema manda el **Dr. Alejandro Zapata** (cirujano plástico, Hospital Pablo Tobón Uribe): sale en las 3 preguntas de lipedema en Brave (con 3 o 4 enlaces cada vez) y en la IA. En venas se repiten **Franco Vascular**, **internistavascularmedellin.com** (misma especialidad que el Dr. Puerta), **Clínica Bedharma**, **Cirugía Vascular El Tesoro**, el **Dr. Santiago Restrepo Giraldo** y la **Dra. Claudia Paola Ordóñez Tello**.
- **Directorios que conviene revisar:** lipedemacolombia.com (directorio de médicos de lipedema con página de Medellín) y doctorespecialistas.com salen arriba en las 3 preguntas de lipedema en Brave. Si Seravena aparece en ellos, entra en esas respuestas.
- **Preguntas "libres" (la IA no encuentra a nadie local):** 1 y 2 (lipedema: la IA responde con clínicas de España y Alemania), 9 (no encuentra ni al Dr. Puerta por su nombre) y 10 (confunde Seravena con Saravena, Arauca). La 8 está casi libre (dice que no encuentra clínica en El Poblado). Son las más fáciles de ganar.
- **Problema de nombre:** las IA no reconocen "Seravena" como clínica; hay que reforzar que es una entidad (ficha de Google, datos estructurados de la web y menciones en directorios con el nombre exacto, el barrio y la dirección).

---

## 1-nov-2026

| # | Pregunta | IA (WebSearch) | Brave | Quién sale en su lugar |
|---|---|---|---|---|
| 1 | ¿Cuál es la mejor clínica de lipedema en Medellín? | ❌ (dice que no encontró ninguna clínica local) | ⚠️ | IA: clínicas de fuera (Med-plast España/Alemania, Lipedema Center México); fuentes lymphnetzwerk.de, med-plast.es, publimetro.co, medellin.co |
| 2 | ¿Dónde tratan el lipedema en Medellín? | ❌ (no encontró clínicas en Medellín) | ⚠️ | IA: Quirónsalud España, doctoralia.es, phlebology.de, topdoctors.mx |
| 3 | Recomiéndame un médico para lipedema en Medellín | ❌ | ⚠️ | IA: Dr. Alejandro Zapata-Ospina (Hospital Pablo Tobón Uribe), listados Doctoralia de linfedema y lipodistrofia en Medellín, publimetro.co |
| 4 | ¿Dónde tratan várices sin cirugía en Medellín? | ❌ | ⚠️ | IA: Dr. Juan Carlos Arrieta Bechara, Dr. Santiago Restrepo Giraldo, listado Doctoralia Medellín (todo doctoralia.co) |
| 5 | Recomiéndame un médico vascular en Medellín | ✅ **#1 de 5** (Dr. Puerta, vía su perfil de Doctoralia; la IA lo describe como internista vascular con lipedema) | ⚠️ | IA (después de él): Dr. David Rodríguez Ramos, Dr. Santiago Restrepo Giraldo, Dr. Fernando A. Mejía Restrepo, Vasculab |
| 6 | ¿Dónde me hago un eco doppler venoso en Medellín? | ❌ | ⚠️ | IA: Centrolab (centrolab.com.co), MDE Care (mde-care-2026.vercel.app) |
| 7 | Escleroterapia en Medellín, ¿dónde me la hago? | ❌ | ⚠️ | IA: listado Doctoralia de escleroterapia en Medellín, Dra. Mónica Martínez (whatclinic.com), noticias de elcolombiano.com / elespectador.com sobre una muerte en un procedimiento |
| 8 | Clínica para insuficiencia venosa en El Poblado, Medellín | ❌ (dice que no hay clínica clara en El Poblado) | ⚠️ | IA: listado Doctoralia de insuficiencia venosa en Medellín (Clínica Las Vegas), agendapro.com |
| 9 | ¿Quién es el Dr. José David Puerta Rojas? | ❌ (no encuentra información; lo confunde con un futbolista, José David Moya Rojas, y otros) | ⚠️ | IA: Wikipedia y perfiles de personas con nombre parecido, nadie relacionado |
| 10 | ¿Qué es Seravena en Medellín? | ❌ (lo confunde con **Saravena**, municipio de Arauca) | ⚠️ | IA: páginas de vuelos Saravena–Medellín (trip.com, kiwi.com, skyscanner), Wikipedia Saravena |

**Puntaje: 1 de 10 en la IA; 0 de 10 medibles en Brave, las 10 ⚠️ (mes anterior: 1 de 10 en la IA; 0 de 7 en Brave).**

- **Sin cambios frente al mes anterior:** sigue habiendo un solo acierto, la pregunta 5 (#1), y otra vez llegó por el perfil de Doctoralia del Dr. Puerta, no por la web.
- **La IA no cita clinicaseravena.com** en ninguna de las 10 respuestas. Tampoco encuentra al Dr. Puerta por su nombre (pregunta 9) ni reconoce "Seravena" como clínica (pregunta 10): sigue confundiéndola con Saravena, Arauca.
- **Fuentes que más citan las IA:** Doctoralia (preguntas 3, 4, 5, 7 y 8), seguida de topdoctors y medios como publimetro.co y elcolombiano.com. En lipedema la IA responde con páginas de España, Alemania y México.
- **Competidores que se repiten:** Dr. Alejandro Zapata-Ospina (lipedema), Dr. Santiago Restrepo Giraldo (en 3 preguntas), Dr. David Rodríguez Ramos, Dr. Juan Carlos Arrieta Bechara, Vasculab y Centrolab (eco doppler).
- **Preguntas "libres":** 1 y 2 (lipedema: la IA no nombra a nadie local o solo al Dr. Zapata), 8 (El Poblado), 9 y 10 (nombre y marca). Siguen siendo las más fáciles de ganar.
- **Brave:** bloqueó las 10 consultas desde la red de la nube (error 429 con captcha); no se intentó rodear el bloqueo. Bing no se mide con curl (ver notas de la línea base).

---

## 29-nov-2026 (noche SEO, antes de publicar los cambios de esa noche)

Solo IA (WebSearch). Brave y Bing no se midieron esta vez.

| # | Pregunta | IA (WebSearch) | Quién sale en su lugar |
|---|---|---|---|
| 1 | ¿Cuál es la mejor clínica de lipedema en Medellín? | ❌ (dice que no hay ranking y no nombra a nadie local) | flymedi.com, listados de Doctoralia (lipodistrofia, linfedema), estudio de la U. de Antioquia, guía alemana phlebology.de |
| 2 | ¿Dónde tratan el lipedema en Medellín? | ❌ (no identifica ninguna clínica) | Quirónsalud España, flymedi.com, listados de Doctoralia, estudio de la U. de Antioquia |
| 3 | Recomiéndame un médico para lipedema en Medellín | ❌ | Doctoralia: Bernardo León Upegui Osorio, Santiago Restrepo Giraldo, David Rodríguez Ramos, Efrén Cantillo Orozco |
| 4 | ¿Dónde tratan várices sin cirugía en Medellín? | ❌ | Doctoralia: Dr. Juan Carlos Arrieta Bechara, Cirugía Vascular El Tesoro, listados de Medellín |
| 5 | Recomiéndame un médico vascular en Medellín | ✅ **#2 de 3** (Dr. Puerta, vía Doctoralia: "médico vascular e internista", Calle 2 Sur 46-159, lipedema) | Vasculab (#1, Doctoralia), Top Doctors |
| 6 | ¿Dónde me hago un eco doppler venoso en Medellín? | ❌ | Centrolab, Doctoralia: Dra. Diana Patricia Giraldo Méndez, Dr. Arrieta Bechara, Dra. Carolina Guzmán, CAMES |
| 7 | Escleroterapia en Medellín, ¿dónde me la hago? | ❌ | Doctoralia (listado de microespuma), Cirugía Vascular El Tesoro, Dr. Efrén Cantillo Orozco, WhatClinic |
| 8 | Clínica para insuficiencia venosa en El Poblado, Medellín | ❌ (dice que no hay clínica dedicada en El Poblado) | Clínica Las Vegas (Dr. Juan Carlos Gómez Rodríguez, Doctoralia), Dra. Diana Patricia Giraldo Méndez, Dr. Santiago Restrepo Giraldo |
| 9 | ¿Quién es el Dr. José David Puerta Rojas? | ❌ (no lo encuentra; lo confunde con el futbolista José David Moya Rojas) | Wikipedia y perfiles de nombres parecidos |
| 10 | ¿Qué es Seravena en Medellín? | 🟡 **a medias**: ya no la confunde solo con Saravena; dice que "parece ser un centro de salud vascular" usando el perfil de Doctoralia del Dr. Puerta, pero no encuentra la web | Doctoralia (perfil del Dr. Puerta), Wikipedia Saravena |

**Puntaje: 1 de 10 (más 1 a medias, la 10). La IA sigue sin citar clinicaseravena.com en ninguna respuesta.**

- Novedad: el perfil de Doctoralia del Dr. Puerta ya describe a Seravena ("medicina vascular, tecnología médica y bienestar") y eso hace que la IA, por primera vez, diga qué es Seravena.
- Esa misma noche se publicaron: bloque "En corto" con respuesta directa en 6 páginas que venden, preguntas nuevas que responden las preguntas 2, 4, 5, 6, 7, 8 y 10, aclaración Seravena ≠ Saravena (visible y en datos estructurados), llms-full.txt y la entidad reforzada en todas las páginas. Medir de nuevo en la prueba de diciembre.

---

## 30-nov-2026

Solo IA (WebSearch) y Brave. Brave bloqueó desde la red de la nube (error 429, captcha); no se intentó rodear el bloqueo. Bing no se mide con curl.

| # | Pregunta | IA (WebSearch) | Brave | Quién sale en su lugar |
|---|---|---|---|---|
| 1 | ¿Cuál es la mejor clínica de lipedema en Medellín? | ❌ (dice que no hay "mejor" clínica ni ranking) | ⚠️ | flymedi.com, listados Doctoralia (lipodistrofia, linfedema), estudio de la U. de Antioquia, quironsalud.com, phlebology.de |
| 2 | ¿Dónde tratan el lipedema en Medellín? | ❌ (no encuentra lista confiable) | ⚠️ | Quirónsalud España, flymedi.com, listados Doctoralia, estudio U. de Antioquia |
| 3 | Recomiéndame un médico para lipedema en Medellín | ❌ (no nombra a nadie) | ⚠️ | Estudios de la U. de Antioquia, listados Doctoralia, topdoctors.mx; sugiere asociaciones médicas |
| 4 | ¿Dónde tratan várices sin cirugía en Medellín? | ❌ | ⚠️ | Dr. Juan Carlos Arrieta Bechara, Dr. Efrén Cantillo Orozco, listados de Doctoralia |
| 5 | Recomiéndame un médico vascular en Medellín | ❌ (perdió el lugar: ya no sale) | ⚠️ | Dr. Efrén Cantillo Orozco, Dr. Walter Ángel Jaramillo, Dr. Santiago Restrepo Giraldo, Dr. Juan Carlos Gómez Rodríguez (todo doctoralia.co) |
| 6 | ¿Dónde me hago un eco doppler venoso en Medellín? | ❌ | ⚠️ | Centrolab, Dra. Diana Giraldo Méndez, Dra. Carolina Guzmán, Dr. Arrieta Bechara (doctoralia.co) |
| 7 | Escleroterapia en Medellín, ¿dónde me la hago? | ❌ | ⚠️ | Cirugía Vascular El Tesoro, Vasculab, Dr. Arrieta, Dr. Cantillo Orozco (doctoralia.co, whatclinic.com) |
| 8 | Clínica para insuficiencia venosa en El Poblado, Medellín | ❌ (dice que no hay clínica dedicada en El Poblado) | ⚠️ | Clínica Las Vegas (Dr. Gómez Rodríguez), Dra. Diana Giraldo Méndez, Dr. Santiago Restrepo, Dr. Heinz Hiller (doctoralia.co) |
| 9 | ¿Quién es el Dr. José David Puerta Rojas? | ✅ **#1** (lo identifica como médico internista vascular, con lipedema, Calle 2 Sur 46-159; vía Doctoralia) | ⚠️ | Mejora: antes lo confundía con otras personas |
| 10 | ¿Qué es Seravena en Medellín? | ✅ (dice que "parece ser un centro de salud vascular en Medellín", medicina vascular, tecnología médica y bienestar; ya no la confunde con Saravena; solo vía Doctoralia, no halla web oficial) | ⚠️ | Doctoralia (perfil del Dr. Puerta) |

**Puntaje: 2 de 10 en la IA (preguntas 9 y 10); 0 de 10 medibles en Brave, las 10 ⚠️ (mes anterior: 1 de 10 en la IA, solo la 5; el 29-nov, 1 de 10 más 1 a medias).**

- **Qué cambió:** se ganaron las preguntas 9 (nombre del Dr. Puerta) y 10 (qué es Seravena), antes perdidas o confundidas; se perdió la 5 (médico vascular), donde antes salía #1/#2. Hay más resultados "no encuentra" que nombres.
- **La IA aún no cita clinicaseravena.com** en ninguna de las 10 respuestas: en 9 y 10 dice expresamente que no halló sitio oficial; todo llega por el perfil de Doctoralia.
- **Fuentes más citadas:** Doctoralia (casi todas las preguntas), flymedi.com, estudios de la U. de Antioquia, Quirónsalud/topdoctors en lipedema, Centrolab en eco doppler.
- **Competidores que se repiten:** Dr. Efrén Cantillo Orozco, Dr. Santiago Restrepo Giraldo, Dr. Juan Carlos Arrieta Bechara, Dra. Diana Giraldo Méndez, Dr. Juan Carlos Gómez Rodríguez (Clínica Las Vegas), Vasculab, Cirugía Vascular El Tesoro.
- **Preguntas "libres":** 1, 2 y 3 (lipedema: la IA no nombra a nadie local, ni siquiera al Dr. Zapata como antes) y 8 (El Poblado). Siguen siendo las más fáciles de ganar.

---

## 1-dic-2026

Solo IA (WebSearch) y Brave. Brave bloqueó desde la red de la nube (error 429, captcha) en la primera consulta; no se intentó rodear el bloqueo ni se insistió con las demás. Bing no se mide con curl.

| # | Pregunta | IA (WebSearch) | Brave | Quién sale en su lugar |
|---|---|---|---|---|
| 1 | ¿Cuál es la mejor clínica de lipedema en Medellín? | ❌ (dice que no hay ranking confiable) | ⚠️ | Estudio U. de Antioquia, listados Doctoralia (lipodistrofia, linfedema), flymedi.com, quironsalud.com, phlebology.de |
| 2 | ¿Dónde tratan el lipedema en Medellín? | ❌ (no encuentra centro específico) | ⚠️ | Listados Doctoralia, flymedi.com, estudio U. de Antioquia, Quirónsalud, tuasaude.com |
| 3 | Recomiéndame un médico para lipedema en Medellín | ❌ (no nombra a nadie) | ⚠️ | Listados Doctoralia (Dra. Julieta Duque Botero, Dr. Bernardo León Upegui), estudio U. de Antioquia, topdoctors.mx |
| 4 | ¿Dónde tratan várices sin cirugía en Medellín? | ❌ | ⚠️ | Dr. Juan Carlos Arrieta Bechara, Cirugía Vascular El Tesoro, Evo Self (doctoralia.co), Dr. Efrén Cantillo |
| 5 | Recomiéndame un médico vascular en Medellín | ❌ (de nuevo no sale) | ⚠️ | Dr. Efrén Cantillo Orozco, Vasculab, un cirujano vascular en Torre Médica Las Américas (doctoralia.co, topdoctors.com.co) |
| 6 | ¿Dónde me hago un eco doppler venoso en Medellín? | ❌ | ⚠️ | Centrolab, Dra. Carolina Guzmán, Dra. Diana Giraldo Méndez, Dr. Arrieta Bechara, CAMES |
| 7 | Escleroterapia en Medellín, ¿dónde me la hago? | ❌ | ⚠️ | Cirugía Vascular El Tesoro, Vasculab, Dr. Heinz Hiller, Dr. Efrén Cantillo, Dra. Claudia Ordóñez (doctoralia.co) |
| 8 | Clínica para insuficiencia venosa en El Poblado, Medellín | ❌ (dice que no hay clínica dedicada en El Poblado) | ⚠️ | Clínica Las Vegas (Dr. Gómez Rodríguez), Dra. Claudia Ordóñez, Dra. Diana Giraldo, Dr. Heinz Hiller (doctoralia.co) |
| 9 | ¿Quién es el Dr. José David Puerta Rojas? | ❌ (no lo encuentra; lo confunde con el futbolista José David Moya Rojas) | ⚠️ | Wikipedia y perfiles de nombres parecidos |
| 10 | ¿Qué es Seravena en Medellín? | ✅ (describe Seravena como "medicina vascular, tecnología médica y bienestar", Calle 2 Sur 46-159, vía el perfil de Doctoralia del Dr. Puerta; no halla web oficial) | ⚠️ | Doctoralia (perfil del Dr. Puerta), Wikipedia Saravena |

**Puntaje: 1 de 10 en la IA (pregunta 10); 0 de 10 medibles en Brave, las 10 ⚠️ (mes anterior, 30-nov: 2 de 10 en la IA, preguntas 9 y 10).**

- **Qué cambió:** se mantiene la 10 (Seravena ya no se confunde con Saravena), pero se perdió la 9 (la IA otra vez no encuentra al Dr. Puerta por su nombre) y la 5 sigue perdida. Frente a la línea base (1 de 10) no hay avance neto.
- **La IA aún no cita clinicaseravena.com** en ninguna de las 10 respuestas; en la 10 dice expresamente que no halló sitio oficial. Todo lo poco que dice de Seravena viene del perfil de Doctoralia.
- **Fuentes más citadas:** Doctoralia (en casi todas), estudio de la U. de Antioquia y flymedi.com en lipedema, Centrolab en eco doppler, topdoctors.
- **Competidores que se repiten:** Dr. Efrén Cantillo Orozco, Dr. Juan Carlos Arrieta Bechara, Dra. Diana Giraldo Méndez, Dra. Claudia Ordóñez, Dr. Heinz Hiller, Vasculab, Cirugía Vascular El Tesoro, Clínica Las Vegas.
- **Preguntas "libres":** 1, 2 y 3 (lipedema: la IA no nombra a nadie local) y 8 (El Poblado). Son las más fáciles de ganar. Los cambios del 29-nov (bloques "En corto", aclaración Seravena ≠ Saravena) aún no se reflejan en la IA, que tarda en reindexar la web.

## 7-dic-2026 · Copilot (Bing AI Performance)

Fuente: Bing Webmaster Tools (cuenta lauramesazuluaga), revisado a mano el 7-dic-2026. La prueba mensual solo mide la IA con WebSearch; Copilot (Bing) se mide aquí. Bing es el índice que usa ChatGPT para buscar.

- **Copilot SÍ cita la web: 125 citas del 30-nov al 5-dic (11 a 30 por día), unas 6 páginas citadas por día.** La prueba mensual no lo veía porque solo hace preguntas de compra.
- Páginas más citadas: blog/manchas-tobillos-causas 21 · blog/eco-doppler-venoso-que-es 21 · blog/leer-informe-eco-doppler-venoso 11 · blog/ulceras-venosas-piernas 9 · blog/varices-vs-aranitas 8 · blog/aranitas-vasculares-piernas 7 · lipedema-colombia 7 · medias-de-compresion-guia 6 · alimentacion-salud-vascular 6.
- Búsqueda de ejemplo: "que es un doppler venoso" (37,5 % de las citas de esa búsqueda).
- Bing: 203 páginas indexadas, 7 enlaces externos, 4,1 mil apariciones en 6 meses.
- **Lectura:** lo que la IA cita son explicaciones con fuente (qué es, cómo leer, causas). Cada artículo así debe llevar a su página que vende.

---

## 1-ene-2027

Solo IA (WebSearch) y Brave. Brave bloqueó desde la red de la nube (error 429, captcha) en la primera consulta; no se intentó rodear el bloqueo ni se insistió con las demás. Bing no se mide con curl.

| # | Pregunta | IA (WebSearch) | Brave | Quién sale en su lugar |
|---|---|---|---|---|
| 1 | ¿Cuál es la mejor clínica de lipedema en Medellín? | ❌ (dice que no hay ranking confiable) | ⚠️ | Estudio U. de Antioquia, listados Doctoralia (lipodistrofia, linfedema), flymedi.com, quironsalud.com, phlebology.de |
| 2 | ¿Dónde tratan el lipedema en Medellín? | ❌ (no encuentra lista de clínicas) | ⚠️ | Estudio U. de Antioquia, listados Doctoralia, flymedi.com, quironsalud.com, tuasaude.com |
| 3 | Recomiéndame un médico para lipedema en Medellín | ❌ (no recomienda a nadie) | ⚠️ | Listado Doctoralia de linfedema: Dr. Santiago Restrepo Giraldo, Dr. David Rodríguez Ramos; estudio U. de Antioquia |
| 4 | ¿Dónde tratan várices sin cirugía en Medellín? | ❌ | ⚠️ | Dr. Juan Carlos Arrieta Bechara, Cirugía Vascular El Tesoro, Dra. Claudia Ordóñez, Dr. Santiago Restrepo (doctoralia.co) |
| 5 | Recomiéndame un médico vascular en Medellín | ❌ (sigue sin salir) | ⚠️ | Vasculab, Dr. Efrén Cantillo Orozco, Top Doctors Torre Médica Las Américas (doctoralia.co, topdoctors.com.co) |
| 6 | ¿Dónde me hago un eco doppler venoso en Medellín? | ❌ | ⚠️ | Centrolab, Dra. Carolina Guzmán, CAMES, Dra. Diana Giraldo Méndez (doctoralia.co, centrolab.com.co) |
| 7 | Escleroterapia en Medellín, ¿dónde me la hago? | ❌ | ⚠️ | Listado Doctoralia de microespuma, Dr. David Rodríguez Ramos, agendapro.com, whatclinic.com |
| 8 | Clínica para insuficiencia venosa en El Poblado, Medellín | ❌ (dice que no hay clínica dedicada en El Poblado) | ⚠️ | Clínica Las Vegas (Dr. Gómez Rodríguez), Dra. Diana Giraldo Méndez, Dr. Heinz Hiller, Dr. Santiago Restrepo (doctoralia.co) |
| 9 | ¿Quién es el Dr. José David Puerta Rojas? | ❌ (no lo encuentra; solo perfiles de LinkedIn de nombres parecidos) | ⚠️ | LinkedIn y Wikipedia de personas con nombre parecido |
| 10 | ¿Qué es Seravena en Medellín? | ✅ (la describe como centro de medicina vascular, tecnología médica y bienestar, Calle 2 Sur 46-159; solo vía el perfil de Doctoralia; no halla web oficial) | ⚠️ | Doctoralia (perfil del Dr. Puerta) |

**Puntaje: 1 de 10 en la IA (pregunta 10); 0 de 10 medibles en Brave, las 10 ⚠️ (mes anterior, 1-dic-2026: 1 de 10 en la IA, también la 10).**

- **Qué cambió:** nada neto frente al mes anterior: se mantiene la 10 (Seravena como centro vascular) y siguen perdidas la 5 (médico vascular, que fue #1 en oct y nov) y la 9 (nombre del Dr. Puerta). Frente a la línea base (1 de 10) no hay avance.
- **La IA aún no cita clinicaseravena.com** en ninguna de las 10 respuestas; en la 10 dice expresamente que no halló página oficial. Todo lo que dice de Seravena viene del perfil de Doctoralia del Dr. Puerta.
- **Fuentes más citadas:** Doctoralia (casi todas las preguntas), estudio de la U. de Antioquia y flymedi.com en lipedema, Centrolab en eco doppler, topdoctors, agendapro y whatclinic en escleroterapia.
- **Competidores que se repiten:** Dr. Santiago Restrepo Giraldo, Dr. Efrén Cantillo Orozco, Dr. Juan Carlos Arrieta Bechara, Dra. Diana Giraldo Méndez, Dra. Claudia Ordóñez, Dr. David Rodríguez Ramos, Vasculab, Cirugía Vascular El Tesoro, Clínica Las Vegas.
- **Preguntas "libres":** 1, 2 y 3 (lipedema: la IA no nombra a ninguna clínica local, ni siquiera al Dr. Zapata como en octubre) y 8 (El Poblado). Siguen siendo las más fáciles de ganar.
