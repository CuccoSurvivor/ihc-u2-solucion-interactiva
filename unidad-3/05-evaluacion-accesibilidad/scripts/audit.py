"""Auditoría del prototipo U2: axe-core, teclado, tamaños de objetivo, voz.
Uso: python audit.py <ruta index.html> <carpeta salida> <ruta axe.min.js>
"""
import json, os, sys, pathlib
from playwright.sync_api import sync_playwright

PROTO = pathlib.Path(sys.argv[1]).resolve().as_uri()
OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
(OUT / "capturas").mkdir(exist_ok=True)
AXE = pathlib.Path(sys.argv[3]).read_text(encoding="utf-8")
SCREENS = ["inicio", "curso", "contenido", "panel", "foro", "clase"]

DESC_JS = """() => { const e = document.activeElement; if (!e || e === document.body) return {tag:'BODY'};
  const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
  return {tag:e.tagName, id:e.id||'', cls:e.className||'', text:(e.innerText||'').trim().slice(0,40),
          label:e.getAttribute('aria-label')||'', href:e.getAttribute('href')||'',
          visible: r.width>0 && r.height>0 && cs.visibility!=='hidden',
          outline: cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor}; }"""

def go(page, h, device="desktop", dark=False):
    page.evaluate(f"document.querySelector('#{'dMob' if device=='mobile' else 'dDesk'}').click()")
    page.evaluate("h => { location.hash = h; }", h)
    page.wait_for_timeout(300)
    is_dark = page.evaluate("document.querySelector('#app').dataset.theme") == "dark"
    if is_dark != dark:
        page.evaluate("document.querySelector('#darkSw').click()")
        page.wait_for_timeout(250)
        if h != "panel":
            page.evaluate("document.querySelector('#aaBtn').getAttribute('aria-expanded')==='true' && document.querySelector('#closePanel').click()")
    page.wait_for_timeout(1900)  # deja desaparecer el toast

def run_axe(page):
    page.add_script_tag(content=AXE)
    return page.evaluate("""async () => { const r = await axe.run(document, {runOnly:{type:'tag',
        values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}});
        return r.violations.map(v => ({id:v.id, impact:v.impact, help:v.help, tags:v.tags,
          nodes:v.nodes.map(n => ({target:n.target.join(' '), summary:n.failureSummary}))})); }""")

with sync_playwright() as p:
    chrome = os.environ.get("CHROME_PATH")  # opcional: ruta a Chrome; si no, usa el Chromium de Playwright
    b = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1400, "height": 900}, locale="es-CL")
    page = ctx.new_page()
    page.goto(PROTO); page.wait_for_timeout(500)

    # 1) axe-core por pantalla y tema
    axe = {}
    for dark in (False, True):
        for s in SCREENS:
            go(page, s, "desktop", dark)
            key = f"{s}-{'oscuro' if dark else 'claro'}"
            axe[key] = run_axe(page)
            page.screenshot(path=str(OUT / "capturas" / f"axe-{key}.png"))
    (OUT / "axe-resultados.json").write_text(json.dumps(axe, ensure_ascii=False, indent=2), encoding="utf-8")

    # 2) Recorrido con teclado (Tab) en P3 Contenido, modo claro
    page.goto(PROTO + "#contenido"); page.reload(); page.wait_for_timeout(500)
    page.evaluate("localStorage.clear()"); page.reload(); page.wait_for_timeout(500)
    seq = []
    for i in range(30):
        page.keyboard.press("Tab"); seq.append(page.evaluate(DESC_JS))
    kb = {"tab_contenido": seq}

    # 2b) Abrir panel con teclado y seguir el foco
    page.evaluate("document.querySelector('#aaBtn').focus()")
    page.keyboard.press("Enter"); page.wait_for_timeout(200)
    kb["tras_abrir_panel"] = page.evaluate(DESC_JS)
    page.screenshot(path=str(OUT / "capturas" / "teclado-01-panel-abierto-foco.png"))
    panel_seq = []
    for i in range(12):
        page.keyboard.press("Tab"); panel_seq.append(page.evaluate(DESC_JS))
    kb["tab_dentro_panel"] = panel_seq
    page.evaluate("document.querySelector('#readBtn').focus()")
    page.keyboard.press("Enter"); page.wait_for_timeout(400)
    kb["tras_escuchar"] = page.evaluate(DESC_JS)
    page.screenshot(path=str(OUT / "capturas" / "teclado-02-foco-tras-escuchar.png"))
    after = []
    for i in range(4):
        page.keyboard.press("Tab"); after.append(page.evaluate(DESC_JS))
    kb["tabs_tras_escuchar"] = after
    page.evaluate("document.querySelector('#pStop').click()")
    # Escape cierra el panel: ¿dónde queda el foco?
    page.evaluate("document.querySelector('#aaBtn').focus()"); page.keyboard.press("Enter"); page.wait_for_timeout(150)
    page.keyboard.press("Tab"); page.keyboard.press("Escape"); page.wait_for_timeout(150)
    kb["tras_escape"] = page.evaluate(DESC_JS)
    kb["panel_abierto_tras_escape"] = page.evaluate("document.querySelector('#panel').classList.contains('open')")
    # Con el panel abierto, ¿el Tab sale del diálogo hacia el contenido?
    page.evaluate("document.querySelector('#aaBtn').focus()"); page.keyboard.press("Enter"); page.wait_for_timeout(150)
    page.evaluate("document.querySelector('#resetBtn').focus()"); page.keyboard.press("Tab")
    kb["tab_despues_de_restablecer"] = page.evaluate(DESC_JS)
    page.keyboard.press("Escape")

    # 2c) Cambio de pantalla: ¿a dónde va el foco y cambia el título?
    page.evaluate("location.hash='curso'"); page.wait_for_timeout(300)
    page.evaluate("document.querySelector('a.item[href=\"#contenido\"]').focus()")
    page.keyboard.press("Enter"); page.wait_for_timeout(300)
    kb["foco_tras_navegar"] = page.evaluate(DESC_JS)
    kb["titulo_documento"] = page.title()

    # 2d) Clase en vivo: zoom con teclado y desplazamiento con flechas
    page.evaluate("location.hash='clase'"); page.wait_for_timeout(400)
    page.evaluate("document.querySelector('#zIn').focus()")
    page.keyboard.press("Enter"); page.keyboard.press("Enter"); page.wait_for_timeout(300)
    t0 = page.evaluate("document.querySelector('#slide').style.transform")
    page.evaluate("document.querySelector('#stagebox').setAttribute('tabindex','-1')")
    for k in ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"]:
        page.keyboard.press(k)
    page.wait_for_timeout(200)
    t1 = page.evaluate("document.querySelector('#slide').style.transform")
    kb["zoom"] = {"transform_tras_zoom": t0, "transform_tras_flechas": t1,
                  "stagebox_enfocable_por_defecto": False,
                  "badge": page.evaluate("document.querySelector('#zbadge').textContent")}
    page.screenshot(path=str(OUT / "capturas" / "teclado-03-zoom-clase.png"))
    (OUT / "teclado-resultados.json").write_text(json.dumps(kb, ensure_ascii=False, indent=2), encoding="utf-8")

    # Captura del indicador de foco sobre fondo claro
    page.evaluate("location.hash='inicio'"); page.wait_for_timeout(300)
    page.evaluate("document.querySelector('#aaBtn').focus()")
    page.keyboard.press("Shift+Tab"); page.keyboard.press("Tab")
    page.locator("#device").screenshot(path=str(OUT / "capturas" / "teclado-04-indicador-foco-claro.png"))

    # 3) Tamaño de objetivos táctiles en modo celular
    targets = {}
    for s in ["contenido", "panel", "foro", "clase"]:
        go(page, s, "mobile", False)
        if s == "contenido":
            page.evaluate("document.querySelector('#readBtn').click()"); page.wait_for_timeout(300)
        targets[s] = page.evaluate("""() => [...document.querySelectorAll('#app button, #app a, #app textarea')]
          .filter(e => { const r = e.getBoundingClientRect(); return r.width>0 && r.height>0; })
          .map(e => { const r = e.getBoundingClientRect(); return {id:e.id, cls:e.className,
             text:(e.getAttribute('aria-label')||e.innerText||'').trim().slice(0,30),
             w:Math.round(r.width), h:Math.round(r.height)}; })""")
        if s == "contenido":
            page.evaluate("document.querySelector('#pStop').click()")
    (OUT / "objetivos-tactiles.json").write_text(json.dumps(targets, ensure_ascii=False, indent=2), encoding="utf-8")

    # 4) Tamaño de letra máximo y cobertura del escalado
    go(page, "panel", "mobile", False)
    for _ in range(3): page.evaluate("document.querySelector('#fsUp').click()")
    page.wait_for_timeout(200)
    scale = page.evaluate("""() => ({scale:getComputedStyle(document.querySelector('#app')).getPropertyValue('--scale'),
       cuerpo: getComputedStyle(document.querySelector('#main')).fontSize,
       panel: getComputedStyle(document.querySelector('#panel')).fontSize,
       panel_sub: getComputedStyle(document.querySelector('.row .sub')).fontSize,
       velocidades: getComputedStyle(document.querySelector('#speeds button')).fontSize,
       menu: getComputedStyle(document.querySelector('.nav a')).fontSize,
       etiqueta_nivel: document.querySelector('#fsLbl').textContent,
       fsUp_deshabilitado: document.querySelector('#fsUp').disabled})""")
    page.locator("#device").screenshot(path=str(OUT / "capturas" / "texto-max-panel-movil.png"))
    page.evaluate("document.querySelector('#closePanel').click()"); page.wait_for_timeout(200)
    page.locator("#device").screenshot(path=str(OUT / "capturas" / "texto-max-contenido-movil.png"))
    page.evaluate("document.querySelector('#resetBtn').click()")
    (OUT / "escala-texto.json").write_text(json.dumps(scale, ensure_ascii=False, indent=2), encoding="utf-8")

    # 5) Voz: disponibilidad de voces y comportamiento del dictado
    voz = page.evaluate("""async () => { await new Promise(r=>setTimeout(r,800));
       const v = speechSynthesis.getVoices(); return {voces_total:v.length, voces_es:v.filter(x=>/^es/i.test(x.lang)).length,
       speechRecognition: !!(window.SpeechRecognition||window.webkitSpeechRecognition)}; }""")
    go(page, "foro", "desktop", False)
    page.evaluate("document.querySelector('#mic').click()"); page.wait_for_timeout(3500)
    voz["texto_en_campo_tras_dictar"] = page.evaluate("document.querySelector('#reply').value")
    voz["estado_mostrado"] = page.evaluate("document.querySelector('#micStatus').textContent")
    page.locator("#device").screenshot(path=str(OUT / "capturas" / "dictado-sin-microfono.png"))
    page.evaluate("[...document.querySelectorAll('.btn.primary')].find(b=>b.textContent==='Publicar').click()")
    page.wait_for_timeout(500)
    voz["respuesta_tras_publicar"] = {"campo": page.evaluate("document.querySelector('#reply').value")[:40],
        "toast": page.evaluate("document.querySelector('#toast').className"),
        "posts": page.evaluate("document.querySelectorAll('.post').length")}
    (OUT / "voz-resultados.json").write_text(json.dumps(voz, ensure_ascii=False, indent=2), encoding="utf-8")

    # 5b) Lectura en voz alta sin voces: estado del reproductor a los 3 y 6 s
    go(page, "contenido", "desktop", False)
    page.evaluate("document.querySelector('#aaBtn').click()"); page.evaluate("document.querySelector('#readBtn').click()")
    estados = []
    for _ in range(2):
        page.wait_for_timeout(3000)
        estados.append(page.evaluate("({estado:document.querySelector('#pState').textContent, frase_resaltada:[...document.querySelectorAll('.s')].findIndex(s=>s.classList.contains('now')), hablando:speechSynthesis.speaking})"))
    page.locator("#device").screenshot(path=str(OUT / "capturas" / "lectura-sin-voz.png"))
    page.evaluate("document.querySelector('#pStop').click()")
    voz["lectura_a_los_3_y_6_s"] = estados
    (OUT / "voz-resultados.json").write_text(json.dumps(voz, ensure_ascii=False, indent=2), encoding="utf-8")

    # Capturas de contexto en celular (claro / oscuro)
    for s, d in [("inicio", False), ("panel", False), ("panel", True), ("contenido", True)]:
        go(page, s, "mobile", d)
        page.locator("#device").screenshot(path=str(OUT / "capturas" / f"movil-{s}-{'oscuro' if d else 'claro'}.png"))
    b.close()
print("ok")
