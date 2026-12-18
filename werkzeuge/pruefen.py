#!/usr/bin/env python3
"""Prüft die Regeln der Sprachdetektei. Aufruf im Hauptordner:  python3 werkzeuge/pruefen.py

Geprüft wird:
  1. Im Hauptordner liegen nur die bekannten Ordner und Dateien (keine versehentlich hochgeladene Kopie).
  2. Der Einwilligungs-Block steckt wortgleich in jedem Spiel, das etwas speichert.
  3. Programme/puzzles/liste.js und die Dateien im Ordner passen zusammen.
  4. Jede Seite hat doctype, lang="de", Content-Security-Policy, no-referrer und einen Titel;
     Programme haben außerdem ein Favicon und den Titel „… – Komma ermittelt“, Zoomen bleibt erlaubt.
  5. Keine Seite lädt etwas von fremden Servern.
  6. Die eingebetteten Skripte sind fehlerfrei lesbar (nur wenn node installiert ist).

Endet mit Fehlercode 1, sobald etwas nicht stimmt. GitHub führt die Prüfung bei jedem Push aus
(.github/workflows/pruefen.yml).
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

WURZEL = pathlib.Path(__file__).resolve().parent.parent
ERLAUBT = {
    '.git', '.github', '.gitignore', '.nojekyll', 'Programme', 'assets', 'werkzeuge',
    '404.html', 'CNAME', 'LICENSE', 'README.md', 'datenschutz.html', 'impressum.html',
    'index.html', 'lizenzen.html', 'robots.txt', 'sitemap.xml',
}
BLOCK = re.compile(r'<!-- EINWILLIGUNG -->\n<script>\n(.*?)\n</script>\n<!-- /EINWILLIGUNG -->', re.S)
SPEICHERT = re.compile(r'localStorage\.(setItem|getItem)|indexedDB\.open')

fehler = []


def melde(wo, was):
    fehler.append(f'{wo}: {was}')


def lies(pfad):
    return pfad.read_text(encoding='utf-8')


# ---------- 1. Hauptordner ----------
for eintrag in sorted(WURZEL.iterdir()):
    if eintrag.name not in ERLAUBT:
        melde(eintrag.name, 'gehört nicht in den Hauptordner (versehentlich hochgeladen?). '
                            'Wenn doch: in werkzeuge/pruefen.py unter ERLAUBT eintragen.')

# ---------- 2. Einwilligung ----------
quelle = lies(WURZEL / 'assets' / 'js' / 'einwilligung.js').strip()
einbau = lies(WURZEL / 'werkzeuge' / 'einwilligung_einbauen.py')
spiele = set(re.findall(r"'([^']+\.html)'", einbau.split('SPIELE', 1)[1].split(']', 1)[0]))
for pfad in sorted((WURZEL / 'Programme').glob('*.html')):
    text = lies(pfad)
    treffer = BLOCK.search(text)
    ohne_block = BLOCK.sub('', text)
    if SPEICHERT.search(ohne_block):
        if pfad.name not in spiele:
            melde(pfad.name, 'speichert etwas, steht aber nicht in SPIELE (werkzeuge/einwilligung_einbauen.py)')
        if not treffer:
            melde(pfad.name, 'speichert etwas, hat aber keinen Einwilligungs-Block')
        if 'KommaSpeicher.darf()' not in ohne_block:
            melde(pfad.name, 'speichert etwas, fragt aber nie KommaSpeicher.darf()')
    if treffer and treffer.group(1) != quelle:
        melde(pfad.name, 'Einwilligungs-Block weicht von assets/js/einwilligung.js ab '
                         '(python3 werkzeuge/einwilligung_einbauen.py ausführen)')
for name in sorted(spiele):
    if not (WURZEL / 'Programme' / name).is_file():
        melde(name, 'steht in SPIELE, die Datei fehlt aber')

# ---------- 3. Code-Liste ----------
ordner = WURZEL / 'Programme' / 'puzzles'
liste = re.search(r'puzzleListe\(`(.*?)`\)', lies(ordner / 'liste.js'), re.S)
codes = {}
if not liste:
    melde('liste.js', 'puzzleListe(`…`) nicht gefunden')
else:
    for zeile in liste.group(1).splitlines():
        teile = zeile.split('#')[0].split()
        if not teile:
            continue
        if len(teile) != 2:
            melde('liste.js', f'Zeile nicht lesbar: {zeile.strip()}')
            continue
        code, datei = teile[0].upper(), teile[1]
        if not re.fullmatch(r'[A-Z0-9]{5}', code):
            melde('liste.js', f'Code {code} hat nicht genau 5 Zeichen (Buchstaben und Ziffern)')
        if code in codes:
            melde('liste.js', f'Code {code} kommt doppelt vor')
        codes[code] = datei
        if not (ordner / datei).is_file():
            melde('liste.js', f'{code}: Datei {datei} fehlt im Ordner puzzles')
    for pfad in sorted(ordner.glob('*.html')):
        if pfad.name not in codes.values():
            melde(pfad.name, 'liegt im Ordner puzzles, steht aber nicht in liste.js')

# ---------- 4. und 5. Kopf jeder Seite, keine fremden Server ----------
seiten = sorted(p for p in WURZEL.rglob('*.html') if '.git' not in p.parts)
for pfad in seiten:
    name = str(pfad.relative_to(WURZEL))
    text = lies(pfad)
    kopf = BLOCK.sub('', text)[:20000]
    if not text.lstrip().lower().startswith('<!doctype html'):
        melde(name, '<!doctype html> fehlt')
    if not re.search(r'<html[^>]*\blang="de"', kopf):
        melde(name, '<html lang="de"> fehlt')
    if 'http-equiv="Content-Security-Policy"' not in kopf:
        melde(name, 'Content-Security-Policy fehlt')
    if not re.search(r'<meta name="referrer" content="no-referrer"', kopf):
        melde(name, 'no-referrer fehlt')
    titel = re.search(r'<title>(.*?)</title>', kopf, re.S)
    if not titel or not titel.group(1).strip():
        melde(name, '<title> fehlt')
    if re.search(r'user-scalable\s*=\s*no|maximum-scale\s*=\s*1\b', kopf):
        melde(name, 'Viewport sperrt das Zoomen (user-scalable=no / maximum-scale=1)')
    if pfad.parent.name == 'Programme':
        if 'rel="icon"' not in text:
            melde(name, 'Favicon fehlt')
        if titel and not titel.group(1).strip().endswith('– Komma ermittelt'):
            melde(name, 'Titel endet nicht auf „– Komma ermittelt“')
    for marke, attribut, adresse in re.findall(
            r'<(script|link|img|iframe|audio|video|source|embed|object)\b[^>]*?\b(src|href|data)="((?:https?:)?//[^"]+)"', text):
        melde(name, f'lädt etwas von einem fremden Server: <{marke} {attribut}="{adresse[:60]}">')
    if re.search(r'@import\s+(url\()?["\']?(https?:)?//|url\(["\']?(https?:)?//', text):
        melde(name, 'CSS lädt etwas von einem fremden Server')

# ---------- 6. Skripte ----------
node = shutil.which('node')
if node:
    with tempfile.TemporaryDirectory() as tmp:
        for pfad in seiten:
            name = str(pfad.relative_to(WURZEL))
            for nr, (attribute, code) in enumerate(re.findall(r'<script\b([^>]*)>(.*?)</script>', lies(pfad), re.S)):
                if 'src=' in attribute or not code.strip():
                    continue
                art = re.search(r'type="([^"]+)"', attribute)
                if art and art.group(1) not in ('text/javascript', 'module'):
                    continue
                datei = pathlib.Path(tmp) / ('s.mjs' if art and art.group(1) == 'module' else 's.js')
                datei.write_text(code, encoding='utf-8')
                lauf = subprocess.run([node, '--check', str(datei)], capture_output=True, text=True)
                if lauf.returncode:
                    zeilen = [z for z in lauf.stderr.splitlines() if 'Error' in z]
                    melde(name, f'Skript {nr + 1} hat einen Fehler: {zeilen[0] if zeilen else "Syntaxfehler"}')
        for pfad in sorted((WURZEL / 'assets' / 'js').glob('*.js')) + [ordner / 'liste.js']:
            lauf = subprocess.run([node, '--check', str(pfad)], capture_output=True, text=True)
            if lauf.returncode:
                melde(str(pfad.relative_to(WURZEL)), 'Skript hat einen Fehler')
else:
    print('Hinweis: node ist nicht installiert, die Skripte wurden nicht geprüft.')

if fehler:
    print(f'{len(fehler)} Problem(e) gefunden:\n')
    for zeile in fehler:
        print('  ✗', zeile)
    sys.exit(1)
print(f'Alles in Ordnung: {len(seiten)} Seiten, {len(codes)} Akten, {len(spiele)} Spiele mit Einwilligung geprüft.')
