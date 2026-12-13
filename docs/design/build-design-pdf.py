#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Baut aus docs/lehrerhandreichung.md die gestaltete PDF-Fassung der Plotoria-Lehrerhandreichung (Markenhandbuch-Layout).

Aufruf (im Repo-Wurzelordner):  python3 docs/design/build-design-pdf.py
Voraussetzungen: pandoc, poppler-utils (pdfinfo, pdftotext), Node mit playwright (Chromium). Schriften liegen in docs/design/fonts (Inter und Atkinson Hyperlegible Mono, beide SIL OFL).
Vorher Anhang A erzeugen:  node docs/design/erzeuge-anhang-a.js
Ausgabe: docs/lehrerhandreichung-design.pdf (und docs/design/lehrerhandreichung-design.html als Quelle).
"""
import base64, re, subprocess, pathlib, html, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS = ROOT / 'docs'
FONTS = pathlib.Path(__file__).resolve().parent / 'fonts'
OUT_HTML = DOCS / 'design/lehrerhandreichung-design.html'
OUT_PDF = DOCS / 'lehrerhandreichung-design.pdf'

def b64(p): return base64.b64encode(p.read_bytes()).decode()

# ---------- Markdown -> HTML-Fragment ----------
md = (DOCS / 'lehrerhandreichung.md').read_text(encoding='utf-8')
# Titel, Inhaltsverzeichnis und Fußnote werden vom Layout selbst erzeugt
body_md = md.split('\n---\n', 1)[1]            # ab Kapitel 1
body_md = re.sub(r'\n---\n\n\*Plotoria ist ein privates Projekt.*?\*\n', '\n', body_md, flags=re.S)  # Schlussfußnote entfällt, das Layout setzt eine eigene Rückseite
frag = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5', '--wrap=none'], input=body_md,
                      capture_output=True, text=True, check=True).stdout

# Bildpfade: images/handreichung/x.png -> absolut
frag = frag.replace('src="images/', f'src="file://{DOCS}/images/')

# Bilder mit Alt-Text als Abbildung mit Bildunterschrift
frag = re.sub(r'<p><img src="([^"]+)" alt="([^"]*)" ?/?></p>',
              lambda m: f'<figure><img src="{m[1]}" alt=""><figcaption>{m[2]}</figcaption></figure>', frag)

# Kästen aus Blockquotes: Art nach dem fetten Anfangswort
def box(m):
    inner = m[1]
    head = re.search(r'<strong>([^<]*)</strong>', inner)
    h = (head[1] if head else '').lower()
    if re.search(r'wichtig|lösungsdatei|stand: vorschau|hinweis zu maßen', h):
        kind = 'merke'
    elif re.search(r'tipp|hinweis|wie diese|zur einordnung|stolperstein', h):
        kind = 'hinweis'
    else:
        kind = 'hinweis'
    return f'<aside class="{kind}">{inner}</aside>'
frag = re.sub(r'<blockquote>(.*?)</blockquote>', box, frag, flags=re.S)

# Absätze, die mit "Hefteintrag." beginnen: Merke-Balken; "Stolperstein(e)." und "Sicherheit." als Fehler/Hinweis
frag = re.sub(r'<p><strong>Hefteintrag\.?</strong>(.*?)</p>', r'<p class="merke-p"><strong>Hefteintrag.</strong>\1</p>', frag, flags=re.S)
frag = re.sub(r'<p><strong>(Stolpersteine?\.|Stolperstein[^<]*)</strong>', r'<p class="fehler-p"><strong>✗ \1</strong>', frag)
frag = re.sub(r'<p><strong>(Sicherheit\.?|Sicherheit:)</strong>', r'<p class="sicher-p"><strong>\1</strong>', frag)
frag = frag.replace('<p>*', '<p>*')

# Tabellen in Wrapper (für Seitenumbruchsteuerung)
frag = frag.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')

# ---------- Kapitel aufteilen (h2) ----------
parts = re.split(r'(?=<h2 id=)', frag)
intro_html = parts[0]
chapters = []
for p in parts[1:]:
    m = re.match(r'<h2 id="([^"]*)">(.*?)</h2>', p, flags=re.S)
    cid, title = m[1], re.sub(r'<[^>]+>', '', m[2])
    rest = p[m.end():]
    subs = re.findall(r'<h3 id="[^"]*">(.*?)</h3>', rest, flags=re.S)
    subs = [re.sub(r'<[^>]+>', '', s) for s in subs]
    chapters.append(dict(id=cid, title=title, rest=rest, subs=subs))

def split_title(t):
    m = re.match(r'^(\d+|Anhang [A-E])[: ]+(.*)$', t)
    if m: return m[1].replace('Anhang ', ''), m[2].lstrip(': ')
    return '', t

# Kapitelnummern/Buchstaben für Auftaktseiten
items = []
for c in chapters:
    mm = re.match(r'^(\d+)\s+(.*)$', c['title'])
    if mm: c['num'], c['name'], c['kind'] = mm[1], mm[2], 'kap'
    else:
        ma = re.match(r'^Anhang ([A-E]):\s*(.*)$', c['title'])
        c['num'], c['name'], c['kind'] = (ma[1], ma[2], 'anh') if ma else ('', c['title'], 'kap')
    items.append(c)

LEDE = {
 '1': 'Was Plotoria leistet, wo seine Grenzen liegen und warum maßstabsgetreue Graphen im Unterricht helfen.',
 '2': 'In fünf Minuten von der Adresse zur Prüfungsgrafik.',
 '3': 'Algebra, Daten, Darstellung: Reiter, Werkzeuge und Tabs.',
 '4': 'Terme, Definitionsbereiche, Scharen und Parameter eintippen.',
 '5': 'Kurvendiskussion als Text, Tangente, Integral, Stammfunktion.',
 '6': '77 Vorlagen nach LehrplanPLUS und der Graph-Generator für Steckbriefaufgaben.',
 '7': 'Skizze mit dem Stift, Lösung mit Toleranzschlauch.',
 '8': 'Lückentabellen, Binomial- und Normalverteilung, Regression.',
 '9': 'Karopapier, Achsen, Projektor und Schwarz-Weiß.',
 '10': '1 Einheit = 1 cm: PNG, SVG, TikZ und Druckbogen DIN A4.',
 '11': 'Schulaufgabe mit Erwartungshorizont, Beamer-Stunde, Arbeitsblatt.',
 '12': 'Einsatzideen, Vorlagen und Stolpersteine für Jahrgangsstufe 8 bis 13.',
 '13': 'Fehlvorstellungen rund um Graphen erkennen und gezielt abholen.',
 '14': 'Kleine Handgriffe, die die Arbeit erleichtern.',
 '15': 'Offline-Cache, Zwischenablage, Druckmaßstab, bekannte Fehler.',
 '16': 'Keine Cookies, keine Fremdserver, Daten nur im Browser.',
 '17': 'Was angenommen wurde, was fehlt und was noch geprüft werden muss.',
 'A': 'Alle 77 Vorlagen mit Lernbereich, Inhalt und Lösungskennzeichen.',
 'B': 'Vor der Stunde abhaken.',
 'C': 'Tastenkürzel, Eingabe und Exportgrößen auf einer Seite.',
 'D': 'Fünf Stundenentwürfe für Jahrgangsstufe 8 bis 13.',
 'E': 'Technik, Datenschutz, Offline und Lizenz für Kollegium und Schul-IT.',
}

CURVE_OPENER = '<svg class="o-curve" viewBox="0 0 210 120" preserveAspectRatio="none"><path d="M0 100 C40 100 50 20 105 20 S160 90 210 50" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="105" cy="20" r="3.4" fill="currentColor"/></svg>'
toc = []
chap_html = []
for c in items:
    lab = c['num']
    prefix = f'Kapitel {lab}' if c['kind'] == 'kap' else f'Anhang {lab}'
    toc.append((prefix, c['name'], c['id']))
    subs = ''.join(f'<li>{html.escape(s)}</li>' for s in c['subs'][:9])
    opener = (f'<section class="opener {c["kind"]}" id="{c["id"]}"><div class="o-top">{prefix}</div>'
              f'{CURVE_OPENER}<div class="o-num">{lab}</div><h2>{html.escape(c["name"])}</h2>'
              f'<p class="o-lede">{html.escape(LEDE.get(lab,""))}</p>'
              + (f'<ul class="o-subs">{subs}</ul>' if subs else '') + '</section>')
    chap_html.append(opener + f'<section class="chapter">{c["rest"]}</section>')

PAGES = {}
_pf = pathlib.Path(__file__).parent / 'pages.json'
if _pf.exists():
    import json; PAGES = json.loads(_pf.read_text())
toc_html = '<ol class="toc">' + ''.join(
    f'<li><a href="#{i}"><span class="tk">{k}</span><span class="tt">{html.escape(t)}</span><span class="tp">{PAGES.get(i,"")}</span></a></li>' for k, t, i in toc) + '</ol>'

font_faces = f'''
@font-face{{font-family:"Inter";font-weight:400;font-style:normal;src:url(data:font/woff2;base64,{b64(FONTS/'Inter-Regular.woff2')}) format("woff2")}}
@font-face{{font-family:"Inter";font-weight:400;font-style:italic;src:url(data:font/woff2;base64,{b64(FONTS/'Inter-Italic.woff2')}) format("woff2")}}
@font-face{{font-family:"Inter";font-weight:500;font-style:normal;src:url(data:font/woff2;base64,{b64(FONTS/'Inter-Medium.woff2')}) format("woff2")}}
@font-face{{font-family:"Inter";font-weight:600;font-style:normal;src:url(data:font/woff2;base64,{b64(FONTS/'Inter-SemiBold.woff2')}) format("woff2")}}
@font-face{{font-family:"Inter";font-weight:700;font-style:normal;src:url(data:font/woff2;base64,{b64(FONTS/'Inter-Bold.woff2')}) format("woff2")}}
@font-face{{font-family:"Inter Display";font-weight:400 600;src:url(data:font/woff2;base64,{b64(FONTS/'InterDisplay-SemiBold.woff2')}) format("woff2")}}
@font-face{{font-family:"Inter Display";font-weight:700;src:url(data:font/woff2;base64,{b64(FONTS/'InterDisplay-Bold.woff2')}) format("woff2")}}
@font-face{{font-family:"Atkinson Mono";font-weight:200 800;src:url(data:font/woff2;base64,{b64(FONTS/'atkinson-hyperlegible-mono-latin-wght-normal.woff2')}) format("woff2")}}
'''

css = (pathlib.Path(__file__).parent / 'design.css').read_text(encoding='utf-8')

legend = '''<div class="legend"><b>Zeichen</b>
<span><i class="b-merke"></i> Merke, Regel</span><span><i class="b-bsp"></i> Beispiel</span>
<span>☞ Hinweis</span><span>✗ Stolperstein</span><span>Tastenkürzel als <code>Taste</code></span></div>'''

LOGO = base64.b64encode((ROOT / 'icons/icon.svg').read_bytes()).decode()
COVER_SVG = '<svg class="c-plot" viewBox="0 0 210 130" preserveAspectRatio="xMidYMid meet"><g stroke="#2E2A28" stroke-opacity=".5" stroke-width=".5" fill="none"><path d="M10 65H200M10 5V125"/></g><path d="M12 112 C50 112 55 28 105 28 S150 100 198 58" fill="none" stroke="#E8836B" stroke-width="3" stroke-linecap="round"/><path d="M12 98 C60 98 80 118 105 80 S160 30 198 22" fill="none" stroke="#2E6B8A" stroke-width="2" stroke-dasharray="5 4" stroke-linecap="round"/><circle cx="105" cy="28" r="3.6" fill="#2E2A28"/></svg>'

doc = f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Plotoria – Lehrerhandreichung</title>
<style>{font_faces}{css}</style></head><body>
<section class="cover"><div class="c-mark"><img src="data:image/svg+xml;base64,{LOGO}" alt="" class="c-logo">Plotoria</div>
<div class="c-kicker">Funktionsplotter für den Unterricht</div>
<h1>Lehrer&shy;hand&shy;reichung</h1>
<p class="c-sub">Graphen für Arbeitsblätter und Schulaufgaben: Bedienung, Export im Maßstab, Einsatz im Unterricht, Stundenentwürfe.</p>
{COVER_SVG}
<div class="c-meta"><div><b>Stand</b>13.12.2026</div><div><b>Fassung</b>1.0 für die Fachschaft</div><div><b>Zu</b>Plotoria 3.1</div></div>
<div class="c-bar"><i style="background:#FBF4EC"></i><i style="background:#F6B48F"></i><i style="background:#E8836B"></i><i style="background:#2E2A28"></i></div></section>
<section class="front"><h2 class="toch">Inhalt</h2>{toc_html}
<aside class="hinweis"><strong>Wie diese Handreichung zu lesen ist.</strong> Sie beschreibt, was Plotoria kann und wie sich das im Unterricht nutzen lässt. Die Unterrichtsvorschläge sind noch nicht in der Klasse erprobt. Schnellstart in Kapitel 2, Checkliste in Anhang B, fertige Stundenverläufe in Anhang D, Technik und Datenschutz in Anhang E.</aside>
{legend}</section>
{''.join(chap_html)}
<section class="back"><p>Plotoria ist ein privates Projekt von Tobias Schmidbauer und steht unter CC BY-NC 4.0. Code und Teile der Texte entstehen mit Unterstützung von KI-Assistenten (Google Antigravity, Claude); diese Handreichung wurde KI-gestützt erstellt. Die Seite ist ein privates Angebot und steht in keinem Zusammenhang mit einem Dienstherrn oder einer Schule. Schriften: Inter und Atkinson Hyperlegible Mono (SIL Open Font License 1.1). Die Bildschirmfotos stammen aus der laufenden Anwendung.</p></section>
</body></html>'''
OUT_HTML.write_text(doc, encoding='utf-8')

js = f'''
const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{OUT_HTML}');await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{OUT_PDF}',format:'A4',preferCSSPageSize:true,printBackground:true}});await b.close()}})();
'''
subprocess.run(['node', '-e', js], check=True, cwd=ROOT)
# Seitenzahlen der Kapitelauftakte ermitteln und beim nächsten Lauf eintragen
import json
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(OUT_PDF)], capture_output=True, text=True).stdout)[1])
found = {}
for pg in range(1, n + 1):
    t = subprocess.run(['pdftotext', '-f', str(pg), '-l', str(pg), str(OUT_PDF), '-'], capture_output=True, text=True).stdout
    lines = [l.strip() for l in t.splitlines()]
    for k, tt, i in toc:
        if k.upper() in lines and i not in found and 'Inhalt' not in lines[:2]: found[i] = pg
pf = pathlib.Path(__file__).parent / 'pages.json'
changed = (not pf.exists()) or json.loads(pf.read_text()) != found
pf.write_text(json.dumps(found))
if changed and '--second' not in sys.argv:
    subprocess.run([sys.executable, __file__, '--second'], check=True)
print('ok', OUT_PDF, n, 'Seiten')
