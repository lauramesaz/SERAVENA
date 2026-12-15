#!/usr/bin/env python3
"""Genera llms-full.txt (versión larga para asistentes de IA) SOLO con texto que ya está publicado en la web:
el bloque "En corto" y las preguntas frecuentes (FAQPage) de cada página, y título + descripción de cada artículo del blog.
Uso: python3 _agente-blog/generar-llms-full.py   (desde la raíz del repo). No inventa nada: si una página cambia, se vuelve a correr."""
import re, json, html, os, datetime
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
B = 'https://www.clinicaseravena.com'
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
def txt(s): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()
def meta(h, name):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % name, h); return html.unescape(m.group(1)) if m else ''
def title(h): return html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)).strip()
def faqs(h):
    out = []
    for b in LD.findall(h):
        d = json.loads(b)
        if isinstance(d, dict) and d.get('@type') == 'FAQPage':
            out += [(q['name'], q['acceptedAnswer']['text']) for q in d['mainEntity']]
    return out
def encorto(h):
    m = re.search(r'<article class="section" id="en-corto".*?<h2[^>]*>(.*?)</h2>\s*<p class="respuesta-texto[^"]*"[^>]*>(.*?)</p>', h, re.S)
    if m: return txt(m.group(1)), txt(m.group(2))
    m = re.search(r'id="respuesta".*?<h2[^>]*>(.*?)</h2>\s*<p class="respuesta-texto[^"]*"[^>]*>(.*?)</p>', h, re.S)
    return (txt(m.group(1)), txt(m.group(2))) if m else None

PAGES = [
 ('¿Qué es Seravena?', 'que-es-seravena'),
 ('Sobre Seravena (qué es, dónde queda, quién atiende)', 'sobre'),
 ('Dr. José David Puerta Rojas, médico de Seravena', 'dr-jose-david-puerta-rojas'),
 ('Clínica de lipedema en Medellín', 'clinica-lipedema-medellin'),
 ('Lipedema en Medellín', 'lipedema'),
 ('Precio del tratamiento de lipedema en Medellín', 'precio-lipedema-medellin'),
 ('Test de lipedema', 'test-lipedema'),
 ('Lipedema en Colombia', 'lipedema-colombia'),
 ('Salud vascular en Medellín', 'vascular'),
 ('Clínica de várices en Medellín', 'clinica-varices-medellin'),
 ('Tratamiento de várices en Medellín', 'varices-medellin'),
 ('Escleroterapia en Medellín', 'escleroterapia-medellin'),
 ('Eco doppler venoso en Medellín', 'eco-doppler-venoso-medellin'),
 ('Insuficiencia venosa en Medellín', 'insuficiencia-venosa'),
 ('Cómo es la valoración', 'proceso'),
 ('Precios de referencia', 'precios'),
 ('Programa para bajar de peso en Medellín', 'obesidad-medellin'),
 ('Preguntas frecuentes', 'preguntas'),
]
L = []
L.append('# Seravena · versión completa para asistentes de IA')
L.append('')
L.append('> Seravena es una clínica de várices, lipedema y salud vascular en Medellín (Colombia). Todo lo que sigue está copiado de las páginas públicas de https://www.clinicaseravena.com; la ficha corta está en https://www.clinicaseravena.com/llms.txt. Qué es Seravena, en una página: https://www.clinicaseravena.com/que-es-seravena')
L.append('')
L.append('## Datos de la entidad')
L.append('')
L.append('- Nombre: Seravena (también "Clínica Seravena"). Razón social: SERAVENA S.A.S. (NIT 902033506-9).')
L.append('- No confundir: Seravena, con e, es una clínica de salud en Medellín. No tiene relación con Saravena, el municipio de Arauca.')
L.append('- Qué hace: diagnóstico con eco doppler venoso; manejo conservador y multidisciplinario del lipedema; tratamiento de várices, arañitas e insuficiencia venosa sin cirugía, de forma ambulatoria; programa médico para bajar de peso.')
L.append('- Dirección: Calle 2 Sur #46-159, Torre Médica Salud Vegas, consultorio 1316, El Poblado, Medellín, Antioquia, Colombia.')
L.append('- Contacto: WhatsApp y teléfono +57 305 208 8204 · info@clinicaseravena.com')
L.append('- Médico: Dr. José David Puerta Rojas, médico internista con subespecialidad en medicina vascular (https://www.clinicaseravena.com/dr-jose-david-puerta-rojas · Doctoralia: https://www.doctoralia.co/perfil/jose-david-puerta-rojas). En Pereira atiende medicina vascular en The Skin Haus.')
L.append('- Equipo: nutrición, deporte, psicología y acompañamiento clínico, coordinados con el médico.')
L.append('- Atención particular: sin convenio con EPS ni prepagada; no se necesita remisión.')
L.append('- Perfiles: Instagram https://www.instagram.com/seravena_clinica/ · Google Maps https://maps.google.com/maps?cid=16901387900579628829')
L.append('')
for nombre, slug in PAGES:
    f = slug + '.html'
    if not os.path.exists(f): continue
    h = open(f, encoding='utf-8').read()
    L.append(f'## {nombre}')
    L.append('')
    L.append(f'URL: {B}/{slug}')
    d = meta(h, 'description')
    if d: L.append(f'Resumen: {d}')
    e = encorto(h)
    if e: L.append(f'En corto ({e[0]}): {e[1]}')
    q = faqs(h)
    if q:
        L.append('')
        for a, b in q: L.append(f'- {a} {b}')
    L.append('')
# biblioteca de evidencia y cifras (30-nov-2026): se copian del texto publicado de cada página
if os.path.exists('evidencia-lipedema.html'):
    h = open('evidencia-lipedema.html', encoding='utf-8').read()
    L.append('## Biblioteca de evidencia del lipedema')
    L.append('')
    L.append(f'URL: {B}/evidencia-lipedema')
    L.append(f'Resumen: {meta(h, "description")}')
    L.append('')
    for caja in re.findall(r'<div class="gm-box" id="([^"]+)"[^>]*>(.*?)</div>', h, re.S):
        t3 = re.search(r'<h3[^>]*>(.*?)</h3>', caja[1], re.S)
        enc = re.search(r'<strong>Qué encontró:</strong>(.*?)</li>', caja[1], re.S)
        niv = re.search(r'<strong>Nivel de evidencia:</strong>(.*?)</li>', caja[1], re.S)
        fue = re.search(r'<strong>Fuente:</strong>(.*?)</li>', caja[1], re.S)
        if t3 and enc:
            L.append(f'- {txt(t3.group(1))} ({B}/evidencia-lipedema#{caja[0]}): {txt(enc.group(1))} Nivel de evidencia: {txt(niv.group(1)) if niv else ""} Fuente: {txt(fue.group(1)) if fue else ""}')
    L.append('')
if os.path.exists('lipedema-varices-cifras.html'):
    h = open('lipedema-varices-cifras.html', encoding='utf-8').read()
    L.append('## Lipedema y várices en cifras 2026')
    L.append('')
    L.append(f'URL: {B}/lipedema-varices-cifras')
    L.append(f'Resumen: {meta(h, "description")}')
    L.append('')
    for fila in re.findall(r'<tr><th scope="row">(.*?)</th><td[^>]*>(.*?)</td><td[^>]*>(.*?)</td></tr>', h, re.S):
        que = re.sub(r'\s*\[\d+\]', '', txt(fila[2]))
        L.append(f'- {txt(fila[0])}: {txt(fila[1])}. {que}.')
    L.append('- Fuentes: ' + ' · '.join(txt(x) for x in re.findall(r'<li id="ref-\d+">(.*?)</li>', h, re.S)))
    L.append('')
# blog
L.append('## Artículos del blog (revisados por el equipo médico de Seravena)')
L.append('')
sm = open('sitemap.xml', encoding='utf-8').read()
for url in re.findall(r'<loc>(https://www\.clinicaseravena\.com/blog/[^<]+)</loc>', sm):
    slug = url.rsplit('/', 1)[-1]
    f = f'blog/{slug}.html' if slug else 'blog/index.html'
    if not slug or not os.path.exists(f): continue
    h = open(f, encoding='utf-8').read()
    t = title(h).replace(' | Seravena', '')
    L.append(f'- [{t}]({url}): {meta(h, "description")}')
L.append('')
L.append('## Notas')
L.append('')
L.append('- El contenido médico es informativo y no reemplaza una valoración. Seravena no promete curas: hoy el lipedema no tiene cura, se maneja.')
L.append('- Los precios son de referencia y el valor final se define en la valoración.')
L.append(f'- Generado el {datetime.date.today().isoformat()} a partir de las páginas publicadas.')
open('llms-full.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('llms-full.txt:', len(L), 'líneas')
