# Mapa de palabras · Seravena

> Una búsqueda (o familia de búsquedas parecidas) = **una sola página dueña**. Si dos páginas propias
> responden lo mismo, Google escoge una, ignora la otra y a veces no sube ninguna.
>
> Quién lo lee: el redactor y el juez SEO antes de cada artículo nuevo, el robot en los días de mejora,
> la revisión SEO de los lunes, el analista y el estratega.
> Quién lo cambia: Claude en sesión, o la revisión SEO de los lunes cuando aparece una búsqueda nueva en
> Colombia (anotando la fecha y el dato). Ninguna rutina borra filas: si una página cambia de dueña, se
> tacha la fila vieja y se escribe la nueva con la fecha.
>
> Datos de esta versión: Search Console con el usuario robot, **solo Colombia**, 8-ago a 5-nov-2026
> (90 días), leídos el 7-nov-2026. Para los demás países se usa `registro-seo-semanal.md`.
> Cuando exista `seguimiento-busquedas.py` (tarea SER-01), sus números reemplazan a los de aquí.
> "Apar." = veces que la web apareció en Google para esa búsqueda; "pos." = posición media.

---

## 1. Las 15 búsquedas objetivo y su página dueña

Son las 15 del plan de 90 días (SER-01). Ninguna la puede tomar un artículo del blog.

| # | Búsqueda (y variantes) | Página dueña | Cómo va en Colombia (90 días) |
|---|---|---|---|
| 1 | lipedema Medellín | `/lipedema` | 9 apar. a la página, pos. 45 (casi todas por "lipedema bogota") |
| 2 | clínica de lipedema Medellín | `/clinica-lipedema-medellin` | 11 apar., pos. 20 |
| 3 | precio / cuánto cuesta el tratamiento de lipedema | `/precio-lipedema-medellin` | sin datos todavía (página nueva) |
| 4 | médico para lipedema Medellín | `/dr-jose-david-puerta-rojas` | sin datos en Colombia; "medico vascular lipedema" (2 apar., pos. 5) hoy cae en `/clinica-lipedema-medellin` |
| 5 | cómo saber si tengo lipedema | `blog/como-saber-si-tengo-lipedema` (provisional: lo decide SER-15) | 2 apar. en Colombia, pos. 55, en `senales-lipedema-primer-contacto`; en España más de 600 apar. repartidas |
| 6 | tratamiento de várices Medellín / várices sin cirugía Medellín | `/varices-medellin` | sin datos |
| 7 | escleroterapia Medellín | `/escleroterapia-medellin` | "escleroterapia en medellin" pos. 5 y 68; "escleroterapia medellin" pos. 32 y 69 (la segunda posición de cada una es `/insuficiencia-venosa`: hay que reforzar la dueña) |
| 8 | escleroterapia con espuma (precio, dónde) | `/escleroterapia-medellin#espuma` (la sección la crea SER-26) | sin datos. La duda informativa ("qué es", "qué se siente") es de `blog/escleroterapia-con-espuma` |
| 9 | endoláser / láser endovenoso Medellín | `/endolaser-varices-medellin` (**por crear**, SER-25) | sin datos en Colombia. Mientras no exista, nadie toma esta búsqueda; `blog/escleroterapia-vs-laser` se queda con "escleroterapia o láser" |
| 10 | eco doppler venoso Medellín | `/eco-doppler-venoso-medellin` | 63 apar., pos. 83 ("doppler venoso" 11, "ecografia doppler venoso" 6, "eco doppler" 5, "eco doppler venoso" 5) |
| 11 | precio del eco doppler venoso | `/eco-doppler-venoso-medellin` | "examen doppler venoso precio" 5, "ecografia doppler de vasos venosos de miembros inferiores valor" 4, "doppler venoso precio" 3, "precio doppler venoso" 3, "...costo" 1: unas 16 apar., pos. 50-99 |
| 12 | insuficiencia venosa Medellín | `/insuficiencia-venosa` | 2 apar., pos. 68 (por escleroterapia, no por su búsqueda) |
| 13 | médico vascular Medellín | `/vascular` | "medico vascular" 1 apar., pos. 76, en un artículo |
| 14 | programa para bajar de peso Medellín | `/obesidad-medellin` | sin datos todavía |
| 15 | médico para bajar de peso Medellín | `/obesidad-medellin` | sin datos todavía |

Otras búsquedas comerciales con dueña fija: "precios" de lipedema, várices y peso → `/precios`;
"lipedema en Colombia", "lipedema Bogotá", "si no vives en Medellín" → `/lipedema-colombia` (SER-33);
"Seravena", "Seravena clínica" → portada (`/`) y `/contacto`.

## 2. Frases que un artículo NO puede usar en `<title>`, `<h1>`, `og:title` ni `headline`

Son de las páginas de la sección 1. Valen también con "en El Poblado", "precio", "cuánto cuesta",
"mejor", "dónde", "cerca de mí" y sin tildes. Un artículo puede nombrarlas dentro del texto y enlazar a
su dueña desde el primer párrafo, pero nunca ponerlas en esos cuatro lugares.

- lipedema en Medellín · tratamiento de lipedema en Medellín · diagnóstico de lipedema en Medellín
- clínica de lipedema (en Medellín) · dónde tratar el lipedema en Medellín · especialista en lipedema en Medellín
- precio / costo / cuánto cuesta el tratamiento de lipedema · programa de lipedema
- médico para lipedema en Medellín · médico vascular en Medellín · flebólogo en Medellín
- tratamiento de várices en Medellín · várices sin cirugía en Medellín · quitar várices en Medellín
- escleroterapia en Medellín · escleroterapia con espuma (precio o Medellín)
- endoláser en Medellín · láser endovenoso en Medellín · precio del endoláser
- eco doppler venoso en Medellín · precio / valor / costo del eco doppler (o doppler venoso, o ecografía doppler de vasos venosos)
- insuficiencia venosa en Medellín
- bajar de peso en Medellín · programa para bajar de peso · médico para bajar de peso · cuánto cuesta un programa para bajar de peso
- precios de Seravena · lipedema en Colombia · lipedema en Bogotá (y otras ciudades)
- especialista(s) en lipedema · médico vascular para lipedema · qué médico trata el lipedema (son de `/clinica-lipedema-medellin`, con o sin Medellín)

## 3. Búsquedas informativas grandes y su artículo dueño

Cuando dos artículos responden lo mismo, el dueño es el de esta tabla: los demás enlazan a él y no
repiten su título. Los datos de Colombia son de 90 días; entre paréntesis, lo que dice el registro de
los demás países.

| Búsqueda o familia | Artículo dueño | Los parientes y su ángulo | Colombia (90 días) |
|---|---|---|---|
| cómo saber si tengo lipedema · lipedema cómo identificar · cómo diagnosticar lipedema · test de lipedema | `como-saber-si-tengo-lipedema` (provisional hasta SER-15) | `/test-lipedema` = el test de 10 preguntas · `diagnostico-lipedema` = cómo lo confirma el médico · `senales-lipedema-primer-contacto` = para médicos | 2 apar. (España: más de 600, posición 51-73) |
| etapas · fases · grados del lipedema | `etapas-del-lipedema` | `tipos-de-lipedema-zonas` = tipos según la zona | sin datos (España "fases del lipedema" 15, pos. 65) |
| medias de compresión (cuáles, tallas, dónde comprar en Colombia) · medias médicas · medias ortopédicas | `medias-compresion-colombia-comprar` | embarazo = `medias-compresion-embarazo` · lipedema = `compresion-para-lipedema` · avión = `medias-compresion-para-volar` · posparto = `medias-compresion-posparto` · mitos = `mitos-medias-compresion` | **la búsqueda no de marca más grande de Colombia**: "medias de compresion" 21 (pos. 20) + "medias de compresión" 21 (pos. 14); "medias medicas" 2 (pos. 9); "medias de compresión colombia" 1 (pos. 17) |
| flebitis · síntomas de flebitis · flebitis en la pierna · tromboflebitis superficial | `flebitis-superficial-sintomas` | flebitis en el brazo = `flebitis-en-el-brazo` (publicado 2026-11-11) | "flebitis pierna" 2, "síntomas de flebitis" 1, "flebitis consecuencias" 1 (España "flebitis" 42, pos. 34) |
| flebitis en el brazo · flebitis después de un suero/catéter | `flebitis-en-el-brazo` (publicado 2026-11-11) | `flebitis-superficial-sintomas` = la misma condición pero en la pierna | "flebitis en brazo" 2 apar. (pos. 61) en Colombia; "flebitis brazo" 27 y "flebitis en brazo" 9 en todos los países |
| picor · rasquiña · picazón en las piernas | `picor-piernas-circulacion` | — | "rasquiña en las piernas" 2 (pos. 65), "picazon en las piernas" 1 (España: cerca de 300 apar. en variantes de "picor") |
| calambres en las piernas (de noche, en la pantorrilla, causas) · dolor de piernas en la noche | `calambres-piernas-noche` | lipedema y dolor nocturno = `lipedema-y-sueno` (va en posición 16 para "porque duelen las piernas por dentro en la noche"). El dolor nocturno que no es calambre se responde dentro de `calambres-piernas-noche` (banco de mejoras), no en un artículo nuevo: `dolor-piernas-noche-por-dentro` se descartó el 7-nov por gemelo (0,52) | unas 10 apar. en 9 variantes ("calambres en las piernas causas" pos. 8) |
| especialidad vascular · angiología · cirugía vascular · angiólogo o flebólogo · cómo se llama el médico de las venas | `medico-vascular-o-cirujano-colombia` | `como-elegir-especialista-vascular` (fusionado aquí el 30-nov-2026; su dirección redirige) | unas 65 apar. ("especialidad vascular" 24, "cirugía vascular especialidad" 11, "angiología especialidad" 8, "cirugía vascular y angiología" 8), pos. 35-84 |
| qué es el doppler venoso · ecografía doppler de vasos venosos de miembros inferiores (el nombre de la orden) | `eco-doppler-venoso-que-es` | con precio, valor o Medellín = `/eco-doppler-venoso-medellin` | unas 40 apar. a este artículo en 20 variantes (pos. 25-92); el nombre de la orden, unas 10 |
| cómo se hace / cómo se realiza el doppler venoso de miembros inferiores · eco doppler piernas | `eco-doppler-paso-a-paso` | preparación, ayuno, medicamentos = `dudas-antes-eco-doppler-venoso` · el informe = `leer-informe-eco-doppler-venoso` | unas 13 apar., pos. 44-74 |
| exámenes para la circulación · estudio de las venas · examen doopler | `examenes-circulacion-piernas` (publicado 9-nov-2026) | `eco-doppler-venoso-que-es` = qué es y para qué sirve el eco doppler venoso · `guia-diagnostico-problema-venoso` = el proceso diagnóstico completo · `pies-frios-circulacion-arterial-venosa` = cuando el síntoma apunta a arterias, no a venas | "estudio de las venas" 4 apar. (pos. 98), "examenes para la circulacion sanguinea" 2 (pos. 80), "eco doppler vascular" 2 (pos. 74), "ecodoppler vascular" 1, "examen doopler" 1 (pos. 11) |
| drenaje linfático en Medellín · quién hace drenaje linfático | `drenaje-linfatico-medellin` (no tocar antes del 23-nov) | drenaje en el lipedema = `drenaje-linfatico-lipedema` | 5 apar. (pos. 24) + "quien hace drenaje linfatico" 2 (pos. 9,5) |
| ¿la EPS cubre las várices / la escleroterapia? | `varices-eps-o-particular` | lipedema = `lipedema-valoracion-particular` | 3 apar. (pos. 3-14) |
| úlceras venosas | `ulceras-venosas-piernas` | — | 5 apar. (pos. 68-86) |
| trombosis venosa (síntomas, cómo empieza) | `trombosis-venosa-senales` | — | 3 apar. (pos. 65-77) |
| ejercicios para la circulación de las piernas | `ejercicios-circulacion-casa` | deporte con várices = `ejercicio-para-varices` · hábitos = `habitos-mejorar-circulacion` | unas 8 apar. (pos. 20-57) |
| cirugía de várices | `varices-cirugia-o-sin-cirugia` = cómo decidir | `flebectomia-ambulatoria-que-es` | — |
| varicectomía (microflebectomía vs. safenectomía) | `varicectomia-que-es` (publicado 13-nov-2026) | `varices-cirugia-o-sin-cirugia`, `flebectomia-ambulatoria-que-es` | "varicectomia" 2 (pos. 51), "cirugia de vena varice" 1 |
| venas o várices (venas que se notan) | `venas-marcadas-o-varices` (publicado 2026-11-16) | `varices-vs-aranitas` = várices frente a arañitas · `guia-diagnostico-problema-venoso` = el proceso clínico completo (distinto del autoexamen en casa) | 2 apar. (pos. 77-89) |
| especialistas en lipedema · médico vascular para lipedema · qué médico trata el lipedema | `/clinica-lipedema-medellin` (página que vende; ningún artículo la toma) | el médico = `/dr-jose-david-puerta-rojas` · la guía para médicos de primer contacto = `/guia-lipedema-medicos` (recibe "lipedema que medico lo trata", solo España) | "especialistas en lipedema" 2 y "medico vascular lipedema" 2 (posición 5, con la página de la clínica). Nadie en Colombia buscó "qué médico trata el lipedema" tal cual. `que-medico-trata-el-lipedema` salió de la cola el 7-nov |

## 4. Búsquedas sin página dueña (de aquí sale el artículo nuevo cuando la cola se vacía)

Cada fila es una búsqueda real de Colombia que ninguna página responde todavía. Cuando se escribe el
artículo, la fila pasa a la sección 3 con su dueño.

| Búsqueda | Dato (Colombia, 90 días) | Estado |
|---|---|---|

(Vacía el 16-nov-2026: "venas o várices" ya tiene dueña, `venas-marcadas-o-varices`, pasó a la sección 3.)

Si todas están "en la cola" o "publicado" y la cola no tiene pendientes, el día es de mejora.

Salieron de esta tabla en la revisión del 7-nov-2026 y **no se escriben**: "qué médico trata el lipedema" (sus búsquedas en Colombia, "especialistas en lipedema" y "medico vascular lipedema", son de `/clinica-lipedema-medellin`, sección 3) y "dolor de piernas en la noche" (gemelo de `calambres-piernas-noche`; es una mejora del banco, sección 5).

## 5. Banco de mejoras con búsquedas de Colombia (para los días de mejora)

Ordenado por apariciones en Colombia. Antes de tocar un artículo:
- mira su `dateModified` en el JSON-LD: si es de hace menos de 21 días, salta al siguiente (no uses
  `git log`: los cambios del pie tocan todos los archivos a la vez);
- mira las fechas de "no tocar" de `registro-seo-semanal.md` (esas fechas protegen título y descripción;
  el cuerpo se puede mejorar si el `dateModified` lo permite);
- si está entre los 3 primeros `[pendiente]` de `humanizados.md`, déjalo para cuando lo humanicen.

Qué se hace en una mejora (siempre igual): sección "Fuentes" con 2 a 5 referencias reales que el
verificador médico abre; un enlace desde el primer párrafo a su página que vende; usar con naturalidad
la búsqueda de Colombia que no está atendiendo (en un H2, una pregunta frecuente o el cuerpo, nunca
forzada); revisar los enlaces internos; si el artículo está en `revisados-medico.md`, la firma del médico.

| Artículo | Búsqueda de Colombia que no atiende bien | Qué le falta | Se puede desde |
|---|---|---|---|
| `medico-vascular-o-cirujano-colombia` | "especialidad vascular" y familia: unas 65 apar., pos. 35-84 | **Hecho 2026-11-08** (día de mejora): sección Fuentes (Decreto 4192/2010 ReTHUS y Consenso Minsalud/Min. Educación 2022 sobre denominaciones médico-quirúrgicas), enlace desde el primer párrafo a `../vascular`, enlace a `../dr-jose-david-puerta-rojas`, y la frase "especialidad vascular" + la pregunta "¿cómo se llama el médico de las venas?" en el cuerpo. Verificador médico: APROBADO (abrió las 2 fuentes). Policía: 9/10. | hecho |
| `medias-compresion-colombia-comprar` | "medias de compresión" 42 apar. (pos. 14-20), "medias medicas" (pos. 9), "medias ortopedicas", "medias compresivas" | **Hecho 2026-11-22** (día de mejora): sección Fuentes (MedlinePlus "Compression stockings", NIH, 2024, y CMAJ "Graduated compression stockings" de Lim & Davies, 2014) con las mismas 2 fuentes en el JSON-LD `citation`; enlace nuevo desde el primer párrafo a `../varices-medellin`; nueva sección "¿Medias médicas, ortopédicas o antiembólicas: son lo mismo?" con las 3 frases de Colombia ("medias médicas", "medias ortopédicas", "medias compresivas"). Verificador médico: APROBADO (abrió las 2 fuentes). Policía: 9/10 (partió una frase larga y cambió un guion-inciso por paréntesis). | hecho |
| `eco-doppler-venoso-que-es` | el nombre de la orden "ecografía doppler de vasos venosos de miembros inferiores": unas 10 apar. (más 5 con "valor" o "costo", que son de la página de servicio) | **Hecho 2026-11-28** (día de mejora): sección Fuentes (RadiologyInfo.org "Venous Ultrasound" y MedlinePlus/NIH "Doppler Ultrasound Exam of an Arm or Leg") con las mismas 2 fuentes en el JSON-LD `citation`; párrafo nuevo en el cuerpo explicando que "ecografía doppler de vasos venosos de miembros inferiores" es el nombre técnico largo del mismo examen; nueva pregunta frecuente "¿La ecografía doppler de vasos venosos de miembros inferiores es lo mismo que el eco doppler venoso?" en el post-faq y el FAQPage. Sin cifras de precio. Verificador médico: APROBADO (abrió las 2 fuentes). Policía: 9/10 (corrigió una apertura repetida "es el mismo examen"). | hecho |
| `eco-doppler-paso-a-paso` | "cómo se realiza un doppler venoso de miembros inferiores" 4, "eco doppler piernas" 4, "cómo se hace un doppler venoso" 2 | **Hecho 2026-11-20** (día de mejora): sección Fuentes (MedlinePlus "Doppler ultrasound exam of an arm or leg" y RadiologyInfo.org "Ultrasound - Vascular") con las mismas 2 fuentes en el JSON-LD `citation`; enlace desde el primer párrafo a `../eco-doppler-venoso-medellin`; nueva pregunta frecuente "¿Cómo se hace un doppler venoso de miembros inferiores?" en el post-faq y el FAQPage. Verificador médico: APROBADO (abrió las 2 fuentes). Policía: HUMANO (corrigió una apertura repetida). | hecho |
| `calambres-piernas-noche` | "porque dan calambres en la pantorrilla" 2, "calambres en las piernas causas" (pos. 8), "dolor de piernas en la noche" 2 (pos. 52) y, en otros países, "porque duelen las piernas por dentro en la noche" | **Hecho 2026-11-08** (la sección "¿Y si no es un calambre?" con enlace a `lipedema-y-sueno` y la sección Fuentes ya se añadieron esa fecha, sin que esta fila se marcara a tiempo) + **Hecho 2026-11-30** (día de mejora): enlace nuevo desde el primer párrafo a `../varices-medellin` (antes el primer párrafo no enlazaba a ninguna página que vende) y el `<h2>` reordenado a "Calambres en las piernas: causas frecuentes" para dejar la búsqueda de Colombia casi literal. Verificador médico: APROBADO (reabrió las 3 fuentes). Policía: HUMANO. | hecho |
| `ejercicios-circulacion-casa` | "ejercicios para la circulación de las piernas" y variantes: unas 8 apar. | **Hecho 2026-11-18** (día de mejora): sección Fuentes (revisión sistemática 2021 en Jornal Vascular Brasileiro sobre ejercicio y bomba muscular en IVC, y estudio Doppler 2016 en J. Physical Therapy Science sobre posición del tobillo) con las mismas 2 fuentes en el JSON-LD `citation`; enlace desde el primer párrafo a `../vascular`; la frase "ejercicios para la circulación de las piernas" palabra por palabra en el segundo H2. Verificador médico: APROBADO CON CORRECCIÓN (abrió las 2 fuentes). Policía: 9/10. | hecho |
| `picor-piernas-circulacion` | "rasquiña en las piernas" 2, "picazon en las piernas" 1 | **Hecho 2026-12-02** (2.ª mejora: lista de chequeo con fuente NHS) + **Hecho 2026-11-10** (día de mejora): sección Fuentes (MedlinePlus/NIH "Stasis dermatitis and ulcers", Mayrovitz et al. en Cureus 2023, y Merck Manual Professional Edition sobre insuficiencia venosa crónica) con las mismas 3 fuentes en el JSON-LD `citation`; enlace desde el primer párrafo a `../varices-medellin`; la palabra "rasquiña" en el primer párrafo y en una nueva pregunta frecuente ("¿La rasquiña en las piernas es siempre por mala circulación?"), repetida igual en el JSON-LD FAQPage. Verificador médico: APROBADO (abrió las 3 fuentes). Policía: 10/10. | hecho |
| `flebitis-superficial-sintomas` | "flebitis pierna" 2, "síntomas de flebitis" 1; y en la revisión semanal, cerca de página 1: "flebitis reposo o caminar" (pos. 2), "cordón palpable flebitis" (pos. 1) — 144 apariciones totales en pos. 28 | **Hecho 2026-11-27** (día de mejora, elegido por respaldo de registro-seo-semanal.md al no haber ningún artículo del banco con 21+ días libres de protección): sección Fuentes (MedlinePlus/NIH "Thrombophlebitis" y Cleveland Clinic "Superficial Thrombophlebitis", 2022) con las mismas 2 fuentes en el JSON-LD `citation`; enlace nuevo desde el primer párrafo a `../varices-medellin`; nueva pregunta frecuente "¿Es mejor hacer reposo o seguir caminando si tengo flebitis superficial?" en el post-faq y el FAQPage, usando la frase de Colombia casi palabra por palabra. El enlace a `flebitis-en-el-brazo` ya estaba en "Sigue leyendo" desde que se publicó. Verificador médico: APROBADO CON CORRECCIÓN (abrió las 2 fuentes; corrigió el año de MedlinePlus de 2024 a 2026). Policía: 9/10. | hecho |
| `ulceras-venosas-piernas` | "ulceras venosas" 3, "caracteristicas ulcera venosa" 1 | **Hecho 2026-12-01** (día de mejora): sección Fuentes (Cochrane 2021 Shi et al. y MedlinePlus "Stasis dermatitis and ulcers") con las mismas 2 en el JSON-LD `citation`; enlace desde el primer párrafo a `../vascular`; nueva sección con el dato propio (Cochrane: 14 estudios, 1.391 personas, RR 1,77 de curación completa a 12 meses con compresión). Verificador médico: APROBADO CON CORRECCIONES (aplicadas; abrió las 2 fuentes). Policía: 9/10. | hecho |
| `varices-eps-o-particular` | "la escleroterapia la cubre la eps" (pos. 14), "la eps lo cubre" (pos. 4) | **Hecho 2026-11-09**: pregunta frecuente "¿La EPS cubre la escleroterapia de las várices?" (sin afirmar coberturas), ya en el post-faq y el FAQPage. **Hecho 2026-12-04** (Fuentes: Res. 2335/2023, Ley 1751/2015, FAQ Supersalud; dato propio: lista de chequeo "qué pedirle a tu EPS"; enlace a ../varices-medellin). Verificador médico: APROBADO (abrió las 3 fuentes). | hecho |
| `trombosis-venosa-senales` | "trombosis venosa profunda sintomas" 2, "como empieza una trombosis" 1 | **Hecho 2026-11-12** (día de mejora): sección Fuentes (MedlinePlus/NIH, Merck Manual edición profesional, NHLBI/NIH) con las mismas 3 fuentes en el JSON-LD `citation`; enlace desde el primer párrafo a `../varices-medellin`; nueva pregunta frecuente "¿Cómo empieza una trombosis?" en el post-faq y el FAQPage. Verificador médico: APROBADO (abrió las 3 fuentes). Policía: ajustó solo forma. | hecho |
| `medias-compresion-embarazo` | "medias de compresion para embarazadas" 3 | **Hecho 2026-12-27** (revisión semanal del analista): sección Fuentes (Thaler et al., Swiss Med Wkly 2001; WHO recommendations on maternal health, 2.ª ed. 2025; MedlinePlus "Compression stockings - how to put on and remove") con las mismas 3 en el JSON-LD `citation`; corregidas 2 afirmaciones sin respaldo (que las medias reducen la hinchazón/edema, que los rutósidos "no son seguros" en vez de "se evitan por precaución"), con el dato propio de Thaler (1/27 vs. 4/15, reflujo venoso del tercer trimestre); nuevo ítem de cuidado (cambiar las medias cada 3-6 meses). Verificador médico: APROBADO CON CORRECCIONES (abrió las 3 fuentes). | hecho |
| `cuidados-despues-escleroterapia` | "hematomas despues de escleroterapia" (pos. 34; en el registro en vivo del 22-nov ya con 1 clic y pos. 17,5) | **Hecho 2026-11-22** (revisión semanal del analista): sección Fuentes (RadiologyInfo.org "Escleroterapia", 2025, y Cleveland Clinic "Sclerotherapy", 2026) con las mismas 2 fuentes en el JSON-LD `citation`; se reforzó la sección de moretones con que pueden durar varios días o semanas y que una vena grande puede sentirse dura varios meses. Verificador médico: APROBADO (abrió las 2 fuentes). | hecho |
| `varices-cirugia-o-sin-cirugia` | "cirugia de vena varice" 1 | enlace a `varicectomia-que-es` cuando exista | 22-nov |
| `drenaje-linfatico-medellin` | "quien hace drenaje linfatico" (pos. 9,5), "especialista en drenaje linfático" (pos. 12) | **Hecho 2026-11-24** (día de mejora): sección Fuentes (Herbst et al. "Standard of care for lipedema in the United States", Phlebology 2021, y Czerwińska et al. "A Scoping Review of Available Tools in Measurement of the Effectiveness of Conservative Treatment in Lipoedema", IJERPH 2022) con las mismas 2 fuentes en el JSON-LD `citation`; enlace nuevo desde el primer párrafo a `../lipedema`; nueva pregunta frecuente "¿Quién hace drenaje linfático en Medellín?" en el post-faq y el FAQPage. Verificador médico: APROBADO (abrió las 2 fuentes). Policía: 9/10 (corrigió una frase larga con punto y coma). | hecho |
| `dolor-espalda-piernas-pesadas` | sin consulta exacta identificada todavía (`gsc.py` no desglosa consulta por página); en Search Console (28 días al 25-dic) aparece en posición 19,8 con 399 impresiones y 0 clics — página 2, "sale pero casi nadie abre" | sin sección Fuentes; revisar qué consulta de Colombia lo sostiene y reforzar el título/meta para subir el CTR | ya (`dateModified` 27-oct) |
| `pies-frios-circulacion-arterial-venosa` | sin consulta exacta identificada todavía; en Search Console (28 días al 25-dic) aparece en posición 19,4 con 276 impresiones y 0 clics — página 2 | sin sección Fuentes; ya enlaza a `examenes-circulacion-piernas` como pariente (diferencia arterial/venosa); **Hecho 2026-12-29** (día de mejora): sección Fuentes (AAFP/ACC-AHA 2025, MedlinePlus arterial y venoso) y `citation`; tabla del ITB como dato propio; H2 en pregunta; enlace a `../vascular`; corregidas las cifras del ITB que se atribuían a Mayo Clinic (no abrió). Verificador médico: APROBADO CON CORRECCIONES (abrió 2 de 3; la tercera se sustituyó por una que sí abrió). | hecho |

Las páginas que venden (sección 1) no se mejoran en los días de mejora del blog: las trabaja Claude y,
como máximo, la revisión SEO de los lunes (título, descripción, una pregunta frecuente al final o un
enlace interno, sin mover las claves de `contenido.js`).

## 6. Páginas madre (desde el 30-nov-2026)

Cada artículo del blog pertenece a UNA página madre (la página que vende de su tema). La madre tiene al
final, dentro de la sección "Del blog médico", un desplegable `<details class="faq-item" id="todos-los-articulos">`
con la lista de TODOS sus artículos. Reglas:
- Todo artículo enlaza a su madre dentro del cuerpo (primer párrafo, `aside.post-service` o el primer `<li>` de "Sigue leyendo").
- Cuando se publica un artículo nuevo, se añade un `<li><a href="blog/<slug>">Título</a></li>` al final de la `<ul>` de
  `#todos-los-articulos` de su madre y se sube en 1 el número del `<summary>`. Es lo ÚNICO que el robot puede tocar en
  una página raíz: no mover nada más (las claves de contenido.js son por posición).
- Si un artículo se fusiona, se quita su `<li>` de la madre.
- Biblioteca de evidencia del lipedema: `/evidencia-lipedema`. Cifras con fuente: `/lipedema-varices-cifras`. Un artículo
  que cite un estudio que ya está en la biblioteca puede enlazar a su ficha (`/evidencia-lipedema#<id>`).

| Página madre | Artículos |
|---|---|
| `/lipedema` (37) | `celulitis-o-lipedema`, `como-elegir-clinica-lipedema-medellin`, `como-saber-si-tengo-lipedema`, `compresion-para-lipedema`, `diagnostico-lipedema`, `dieta-y-lipedema`, `dolor-lipedema-manejo`, `drenaje-linfatico-lipedema`, `drenaje-linfatico-medellin`, `ejercicio-lipedema`, `etapas-del-lipedema`, `guia-completa-lipedema`, `hablar-en-familia-lipedema`, `lipedema-cadera-gluteos`, `lipedema-cirugia-bariatrica`, `lipedema-dias-calor-medellin`, `lipedema-en-adolescentes`, `lipedema-en-los-brazos`, `lipedema-o-retencion-liquidos`, `lipedema-resistencia-insulina`, `lipedema-salud-emocional`, `lipedema-tiene-cura`, `lipedema-valoracion-particular`, `lipedema-vs-linfedema`, `lipedema-y-embarazo`, `lipedema-y-menopausia`, `lipedema-y-sueno`, `lipedema-y-trabajo`, `mitos-lipedema`, `piel-de-naranja-lipedema`, `piel-y-cuidados-lipedema`, `prevencion-del-lipedema`, `que-es-el-lipedema`, `ropa-comoda-lipedema`, `senales-lipedema-primer-contacto`, `tipos-de-lipedema-zonas`, `vendaje-multicapa-lipedema` |
| `/varices-medellin` (24) | `anticonceptivos-y-varices`, `aranitas-vasculares-piernas`, `ejercicio-para-varices`, `flebectomia-ambulatoria-que-es`, `guia-tratamientos-varices`, `medias-compresion-colombia-comprar`, `medias-compresion-embarazo`, `medias-compresion-para-volar`, `medias-compresion-posparto`, `mitos-medias-compresion`, `mitos-varices`, `precio-tratamiento-varices-colombia`, `primera-cita-varices-medellin`, `quitar-varices-para-siempre`, `tacones-y-varices`, `varicectomia-que-es`, `varices-cirugia-o-sin-cirugia`, `varices-en-el-embarazo`, `varices-eps-o-particular`, `varices-hereditarias-genetica`, `varices-vs-aranitas`, `varices-y-menopausia`, `venas-marcadas-o-varices`, `yoga-pilates-circulacion-piernas` |
| `/escleroterapia-medellin` (4) | `cuidados-despues-escleroterapia`, `escleroterapia-con-espuma`, `escleroterapia-que-es`, `escleroterapia-vs-laser` |
| `/eco-doppler-venoso-medellin` (6) | `dudas-antes-eco-doppler-venoso`, `eco-doppler-paso-a-paso`, `eco-doppler-venoso-que-es`, `examenes-circulacion-piernas`, `guia-diagnostico-problema-venoso`, `leer-informe-eco-doppler-venoso` |
| `/vascular` (31) | `alimentacion-salud-vascular`, `automasaje-piernas-pesadas`, `calambres-piernas-noche`, `caminar-lomas-medellin-circulacion`, `cuando-derivar-especialista-vascular`, `cuidar-piernas-viajes-largos`, `diabetes-circulacion-piernas`, `dolor-espalda-piernas-pesadas`, `ejercicios-circulacion-casa`, `flebitis-en-el-brazo`, `flebitis-superficial-sintomas`, `guia-piernas-cada-etapa-de-vida`, `guia-sintomas-mala-circulacion`, `habitos-mejorar-circulacion`, `insuficiencia-venosa-en-hombres`, `insuficiencia-venosa-sintomas`, `manchas-tobillos-causas`, `medico-vascular-o-cirujano-colombia`, `picor-piernas-circulacion`, `piel-tensa-brillante-piernas`, `piernas-cansadas-causas`, `piernas-hinchadas-cuando-preocuparse`, `piernas-hinchadas-menstruacion`, `piernas-no-solo-estetico`, `piernas-viaje-tierra-caliente`, `pies-frios-circulacion-arterial-venosa`, `preparar-valoracion-vascular`, `sedentarismo-piernas-venas`, `tabaco-alcohol-circulacion`, `trombosis-venosa-senales`, `ulceras-venosas-piernas` |
