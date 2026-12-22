# -*- coding: utf-8 -*-
"""Baut alle Seiten der Website aus _src/texte.py:  python _src/bau.py
Schreibt 28 Seiten (7 Seiten in 4 Sprachen), die Weiterleitungen der alten Adressen, 404.html und sitemap.xml.
impressum.html und datenschutz.html werden von Hand gepflegt. Ordner mit _ veröffentlicht GitHub Pages nicht."""
import hashlib, json, pathlib, re
from texte import *
from quellen import *

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOST = 'https://zhdanov-kanzlei.de'
TEL = 'tel:+493070012509'
MAIL = 'office@zhdanov-kanzlei.de'
ADR = 'Kurfürstendamm 96, 10709 Berlin'


def ver(p):
    return p + '?v=' + hashlib.md5((ROOT / p.lstrip('/')).read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:8]


def ic(n):
    return f'<svg aria-hidden="true"><use href="#i-{n}"/></svg>'


def ohne(s):
    return re.sub(r'<[^>]+>', '', s).replace('&shy;', '').replace('&nbsp;', ' ')


SYMBOLE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-tel" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M5 3.5h3.6l1.7 4.4-2.2 1.6a12.5 12.5 0 0 0 6.4 6.4l1.6-2.2 4.4 1.7V19a2 2 0 0 1-2.2 2A17 17 0 0 1 3 5.700a2 2 0 0 1 2-2.200Z"/></symbol>
  <symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M3 5.500h18v13H3zM3.500 6l8.500 7 8.500-7"/></symbol>
  <symbol id="i-pfeil" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5.500 15.500 12 9 18.500"/></symbol>
  <symbol id="i-runter" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9.500 6 6 6-6"/></symbol>
</svg>'''


def kopf(l, s):
    t, p = T[l], PFAD[l]
    titel = t['titel'][s] if s == 'start' else t['titel'][s] + ' | Zhdanov Kanzlei'
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{HOST}{PFAD[x][s]}">\n' for x in SPRACHEN)
    ld = ''
    if s == 'start':
        ld = '<script type="application/ld+json">' + json.dumps({
            '@context': 'https://schema.org', '@type': 'LegalService', 'name': 'Zhdanov Kanzlei', 'url': HOST + p['start'], 'telephone': '+49 30 70012509', 'email': MAIL,
            'image': HOST + '/img/kudamm-1400.webp', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Kurfürstendamm 96', 'postalCode': '10709', 'addressLocality': 'Berlin', 'addressCountry': 'DE'},
            'knowsLanguage': SPRACHEN, 'openingHours': ['Mo-Th 09:00-13:00', 'Mo-Th 15:00-18:00', 'Fr 09:00-14:00']}, ensure_ascii=False) + '</script>\n'
    nav = ''.join(f'<a href="{p[x]}"' + (' aria-current="page"' if x == s else '') + f'>{t["nav"][x]}</a>' for x in SEITEN[1:])
    menue = ''.join(f'<li><a href="{p[x]}"' + (' aria-current="page"' if x == s else '') + f'>{t["nav"][x]}</a></li>' for x in SEITEN[1:])
    spr = ''.join(f'<li><a href="{PFAD[x][s]}" hreflang="{x}" lang="{x}"' + (' aria-current="true"' if x == l else '') + f'>{NAMEN[x]}</a></li>' for x in SPRACHEN)
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titel}</title>
<meta name="description" content="{t['beschr'][s]}">
<link rel="canonical" href="{HOST}{p[s]}">
{alt}<link rel="alternate" hreflang="x-default" href="{HOST}{PFAD['de'][s]}">
<meta name="theme-color" content="#102d50">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/img/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/img/favicon-180.png">
<link rel="stylesheet" href="{ver('/css/site.css')}">
{ld}</head>
<body class="s-{s}">
<a class="skip" href="#inhalt">{t['skip']}</a>
{SYMBOLE}
<header class="head">
  <div class="wrap">
    <a class="brand" href="{p['start']}" aria-label="Zhdanov Kanzlei, {t['nav']['start']}">
      <span class="mark"><img class="light" src="/img/logo-light.webp" width="200" height="157" alt=""><img class="navy" src="/img/logo-navy.webp" width="200" height="157" alt=""></span><span>Zhdanov Kanzlei</span></a>
    <nav aria-label="{t['menu_auf'].split()[0]}">{nav}</nav>
    <a class="head-tel" href="{TEL}">{ic('tel')}{t['tel']}</a>
    <details class="lang"><summary aria-label="{t['sprache_wahl']}: {NAMEN[l]}">{l.upper()}{ic('runter')}</summary><ul>{spr}</ul></details>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="{t['menu_auf']}" data-auf="{t['menu_auf']}" data-zu="{t['menu_zu']}">
      <svg class="bars" viewBox="0 0 28 28" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 8h22M3 14h22M3 20h22"/></svg>
      <svg class="x" viewBox="0 0 28 28" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 6 16 16M22 6 6 22"/></svg>
    </button>
  </div>
</header>
<div class="sheet" id="menu">
  <div class="wrap">
    <ul>{menue}</ul>
    <div class="acts">
      <a class="btn btn-navy" href="{TEL}">{ic('tel')}{t['tel']}</a>
      <a class="btn btn-line" href="mailto:{MAIL}">{ic('mail')}{t['mail_schreiben']}</a>
      <ul class="sheet-lang" aria-label="{t['sprache_wahl']}">{spr}</ul>
    </div>
  </div>
</div>
'''


def fuss(l, s):
    t, p = T[l], PFAD[l]
    links = ''.join(f'<li><a href="{p[x]}">{t["nav"][x]}</a></li>' for x in SEITEN[1:])
    bar = '' if s == 'kontakt' else f'''<div class="bar" id="bar">
  <a class="btn btn-line" href="{TEL}">{ic('tel')}{t['anrufen']}</a>
  <a class="btn btn-navy" href="{p['kontakt']}">{ic('mail')}{t['schreiben']}</a>
</div>
'''
    foto = f'{t["foto"]}: <a href="https://commons.wikimedia.org/wiki/File:Intersection_Kurf%C3%BCrstendamm_Joachimsthaler_Stra%C3%9Fe_28-05-2025.jpg" rel="noopener">Roy Zuo</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.{l}" rel="noopener license">CC BY-SA 4.0</a>' if s == 'start' else \
        f'{t["foto"]}: <a href="https://commons.wikimedia.org/wiki/File:Upper_West_(36406721931).jpg" rel="noopener">Steffen Zahn</a>, <a href="https://creativecommons.org/licenses/by/2.0/deed.{l}" rel="noopener license">CC BY 2.0</a>'
    return f'''</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <address><strong>Zhdanov Kanzlei</strong><br>Kurfürstendamm 96<br>10709 Berlin</address>
      <p><a href="{TEL}">{t['tel']}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p>
      <ul>{links}</ul>
    </div>
    <div class="foot-low">
      <p>© 2026 Zhdanov Kanzlei</p><p class="credit">{foto}</p>
      <nav aria-label="{t['impressum']}"><a href="/impressum.html">{t['impressum']}</a><a href="/datenschutz.html">{t['datenschutz']}</a></nav>
    </div>
  </div>
</footer>
{bar}<script src="{ver('/js/site.js')}" defer></script>
</body>
</html>
'''


def kopfbild(h1, lead, extra=''):
    return f'''<section class="top"><img class="top-bild" src="/img/fassade-1700.webp" srcset="/img/fassade-900.webp 900w, /img/fassade-1700.webp 1700w" sizes="(min-width:960px) 60vw, 100vw" width="1700" height="898" alt="">
  <div class="wrap"><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div>
</section>
'''


def anwalt_karte(l, k, name):
    t = T[l][k]
    vor, nach = name.split()
    fok = ''.join(f'<li>{x}</li>' for x in t['fokus'])
    kurz = t['rolle'].split(' · ')
    rolle = kurz[0] + (f'<br>{kurz[1]}' if len(kurz) > 1 else '')
    return f'''<li><a class="karte" href="{PFAD[l]['team']}#{nach.lower()}"><span class="initial" aria-hidden="true">{vor[0]}</span>
        <h3>{vor}<br>{nach}</h3><p class="rolle">{rolle}</p><ul>{fok}</ul><span class="weiter">{T[l]['profil']}{ic('pfeil')}</span></a></li>'''


def profil(l, k, name):
    t, a = T[l], T[l][k]
    vor, nach = name.split()
    fok = ''.join(f'<li>{x}</li>' for x in a['fokus'])
    bio = ''.join(f'<p>{x}</p>' for x in a['bio'])
    weg = ''.join(f'<div><dt>{x}</dt><dd>{y}</dd></div>' for x, y in a['weg'])
    return f'''<article class="profil" id="{nach.lower()}">
  <div class="tafel"><span class="initial" aria-hidden="true">{vor[0]}</span>
    <h2>{vor}<br>{nach}</h2><p class="rolle">{a['rolle'].replace(' · ', '<br>')}</p><ul>{fok}</ul></div>
  <div class="vita">{bio}
    <h3>{a['weg_h']}</h3><dl>{weg}</dl>
    <a class="btn btn-navy" href="{PFAD[l]['kontakt']}">{t['cta']}</a></div>
</article>'''


def zitat(l, x):
    auf, zu = {'de': '„“', 'en': '“”', 'ru': '«»', 'pt': '«»'}[l]
    return f'{auf}{x[:-1]}{zu}.' if l == 'ru' and x.endswith('.') else auf + x + zu


def karussell(l):
    """Bewertungen zum Blättern: ohne JavaScript eine wischbare Reihe, mit JavaScript Pfeile und Zähler."""
    t = T[l]
    li = ''.join(f'''<li><a href="{original(wer, d, s)}" target="_blank" rel="noopener noreferrer"><span class="stars" role="img" aria-label="{t['st_sterne']}">★★★★★</span>
        <blockquote>{zitat(l, x[l])}</blockquote><span class="von"><b>{wer}</b>, {datum(l, d)}<br>{G[g][l]}</span><span class="weiter">{t['st_orig']}{ic('pfeil')}<span class="vh">, {t['neu_tab']}</span></span></a></li>
    ''' for wer, d, g, s, x in BEWERTUNGEN)
    return f'''<div class="karussell" data-seite="{t['st_seite']}">
    <button type="button" class="zur" aria-controls="bahn" aria-label="{t['st_zur']}">{ic('pfeil')}</button>
    <ul class="bahn" id="bahn" tabindex="0" aria-label="{t['st_liste']}">{li}</ul>
    <button type="button" class="vor" aria-controls="bahn" aria-label="{t['st_vor']}">{ic('pfeil')}</button>
    <p class="zaehler" role="status"></p>
  </div>'''


G_LOGO = '<svg viewBox="0 0 48 48" role="img" aria-label="Google"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'


def noten(l):
    """Note und Anzahl je Plattform. Bei Google: Logo ja, keine Sterne neben dem Namen, immer mit Stand."""
    t = T[l]
    return '<ul class="noten">' + ''.join(f'''<li><p class="zahl">{q['note'] if l != 'en' else q['note'].replace(',', '.')}</p><div><h2>{logo}{t['st_auf']} {name}</h2><p>{t['st_zahl'].format(n=q['zahl'], d=datum(l, STAND))}</p></div></li>''' for name, q, logo in (('anwalt.de', ANWALT, ''), ('Google', GOOGLE, G_LOGO))) + '</ul>'


def alle_knoepfe(l):
    t = T[l]
    return '<div class="paar">' + ''.join(f'''<a class="btn btn-line" href="{q['link']}" target="_blank" rel="noopener noreferrer"><span>{text}<span class="vh">, {t['neu_tab']}</span></span></a>''' for q, text in ((ANWALT, t['st_alle']), (GOOGLE, t['st_google']))) + '</div>'


def sprachen(l):
    li = ''.join(f'<li><a href="{PFAD[x]["start"]}" hreflang="{x}" lang="{x}"><strong>{n}</strong><span>{s}</span></a></li>' for x, n, s in SPRACHKACHELN)
    return f'<section class="section zungen"><div class="wrap"><h2>{T[l]["spr_h"]}</h2><ul>{li}</ul></div></section>\n'


def aufruf(l):
    t, p = T[l], PFAD[l]
    return f'''<section class="section ruf" id="kontakt"><div class="wrap">
  <div><h2>{t['kon_h']}</h2><p class="lead">{t['kon_lead']}</p><p class="acts"><a class="btn btn-white" href="{p['kontakt']}">{t['kon_btn']}</a></p></div>
  {wege(l)}
</div></section>
'''


def wege(l):
    t = T[l]
    return f'''<ul class="wege">
    <li><span>{t['k_tel']}</span><a href="{TEL}">{t['tel']}</a></li>
    <li><span>{t['k_mail']}</span><a href="mailto:{MAIL}">{MAIL}</a></li>
    <li><span>{t['k_adr']}</span><p>Zhdanov Kanzlei<br>Kurfürstendamm 96<br>10709 Berlin</p></li>
    <li><span>{t['k_zeit']}</span><p>{t['zeiten']}<br>{t['termin']}</p></li>
  </ul>'''


def start(l):
    t, p = T[l], PFAD[l]
    trust = ''.join(f'<li>{x}</li>' for x in t['trust'])
    geb = ''.join(f'<li><a href="{p["gebiete"]}#{GEBIETE[i][0]}"><h3>{n}</h3><p>{s}</p>{ic("pfeil")}</a></li>' for i, (n, s, _) in enumerate(t['gebiete']))
    return f'''<main id="inhalt">
<section class="hero">
  <picture class="bild"><source media="(max-width:699px) and (orientation:portrait)" srcset="/img/kudamm-hoch-800.webp 800w, /img/kudamm-hoch-1300.webp 1300w" sizes="100vw"><img src="/img/kudamm-1400.webp" srcset="/img/kudamm-900.webp 900w, /img/kudamm-1400.webp 1400w, /img/kudamm-2000.webp 2000w, /img/kudamm-2800.webp 2800w" sizes="(orientation:portrait) 100vw, 68vw" width="2800" height="2381" alt="{t['bild_alt']}" fetchpriority="high"></picture>
  <div class="wrap hero-copy">
    <h1>{t['h1']}</h1>
    <p class="sub">{t['sub']}</p>
    <p class="claim">{t['claim']}</p>
    <div class="acts" id="hero-acts"><a class="btn btn-white" href="{p['kontakt']}">{t['cta']}</a><a class="btn btn-ghost" href="{TEL}">{ic('tel')}<span class="kurz">{t['anrufen']}</span><span class="lang-tel">{t['tel']}</span></a></div>
  </div>
  <div class="trust"><ul class="wrap" aria-label="{t['trust_label']}">{trust}</ul></div>
</section>
<section class="section" id="rechtsgebiete"><div class="wrap">
  <div class="kopf"><h2>{t['geb_h']}</h2><p class="lead">{t['geb_lead']}</p></div>
  <ul class="gebiete">{geb}</ul>
</div></section>
<section class="section mist" id="team"><div class="wrap">
  <div class="kopf"><h2>{t['team_h']}</h2><p class="lead">{t['team_lead']}</p></div>
  <ul class="karten">{anwalt_karte(l, 'mz', 'Michael Zhdanov')}
    {anwalt_karte(l, 'jz', 'Jeannine Zorn')}</ul>
</div></section>
{sprachen(l)}<section class="section mist" id="bewertungen"><div class="wrap">
  <div class="kopf"><h2>{t['st_h']}</h2><p class="lead">{t['st_lead']}</p></div>
  {karussell(l)}
  <p class="alle"><a class="mehr" href="{p['stimmen']}">{t['st_mehr']}{ic('pfeil')}</a><a class="mehr" href="{GOOGLE['link']}" target="_blank" rel="noopener noreferrer">{t['st_google']}{ic('pfeil')}<span class="vh">, {t['neu_tab']}</span></a></p>
  <p class="note">{t['st_note'].format(anwalt=ANWALT['link'], google=GOOGLE['link'])}</p>
</div></section>
<section class="section" id="mehr"><div class="wrap zwei">
  <div id="artikel"><h2>{t['pub_h']}</h2><p>{t['pub_lead']}</p><a class="mehr" href="{p['publikationen']}">{t['pub_link']}{ic('pfeil')}</a></div>
  <div id="karriere"><h2>{t['kar_h']}</h2><p>{t['kar_lead']}</p><a class="mehr" href="{p['karriere']}">{t['kar_link']}{ic('pfeil')}</a></div>
</div></section>
{aufruf(l)}'''


def gebiete(l):
    t, p = T[l], PFAD[l]
    idx = ''.join(f'<li><a href="#{GEBIETE[i][0]}">{n}</a></li>' for i, (n, _, _) in enumerate(t['gebiete']))
    art = ''
    for i, (n, s, x) in enumerate(t['gebiete']):
        punkte = ''.join(f'<li>{y[0].upper() + y[1:]}</li>' for y in s.split(', '))
        art += f'''<article id="{GEBIETE[i][0]}"><h2>{n}</h2><ul class="punkte">{punkte}</ul><p>{x}</p><a class="mehr" href="{p['kontakt']}#thema={GEBIETE[i][0]}">{t['geb_btn']}{ic('pfeil')}</a></article>\n'''
    return '<main id="inhalt">\n' + kopfbild(t['titel']['gebiete'], t['geb_lead']) + f'''<section class="section"><div class="wrap verzeichnis">
  <nav class="index" aria-label="{t['geb_index']}"><ul>{idx}</ul></nav>
  <div class="artikel">{art}<p class="note">{t['hinweis']}</p></div>
</div></section>
<section class="section mist"><div class="wrap">
  <div class="kopf"><h2>{t['team_h']}</h2></div>
  <ul class="karten">{anwalt_karte(l, 'mz', 'Michael Zhdanov')}
    {anwalt_karte(l, 'jz', 'Jeannine Zorn')}</ul>
</div></section>
''' + aufruf(l)


def team(l):
    t = T[l]
    return '<main id="inhalt">\n' + kopfbild(t['team_h'], t['team_lead']) + f'''<section class="section"><div class="wrap profile">
{profil(l, 'mz', 'Michael Zhdanov')}
{profil(l, 'jz', 'Jeannine Zorn')}
</div></section>
''' + sprachen(l) + aufruf(l)


def stimmen(l):
    t = T[l]
    return '<main id="inhalt">\n' + kopfbild(t['st_h'], t['st_lead']) + f'''<section class="section"><div class="wrap">
  {noten(l)}
  {karussell(l)}
  {alle_knoepfe(l)}
  <p class="note">{t['st_note'].format(anwalt=ANWALT['link'], google=GOOGLE['link'])}</p>
  <div class="wer"><img src="/img/michael-zhdanov.webp" width="800" height="800" alt="" loading="lazy"><div><h2>Michael Zhdanov</h2><p>{t['mz']['rolle']}</p><a class="mehr" href="{PFAD[l]['team']}#zhdanov">{t['profil']}{ic('pfeil')}</a></div></div>
</div></section>
''' + aufruf(l)


def publikationen(l):
    t = T[l]
    art = ''.join(f'''<li><a href="https://www.anwalt.de/rechtstipps/{u}.html" target="_blank" rel="noopener noreferrer"><time datetime="{d}">{datum(l, d)}</time><h3 lang="de">{n}</h3><span>{G[g][l]}<span class="vh">, {t['neu_tab']}</span></span>{ic('pfeil')}</a></li>
    ''' for d, n, g, u in ARTIKEL)
    li = ''.join(f'<li><h2>{a}</h2><p>{b}</p><span class="status-neu">{t["pub_status"]}</span></li>' for a, b in t['pub'])
    return '<main id="inhalt">\n' + kopfbild(t['pub_h'], t['pub_lead']) + f'''<section class="section" id="artikel"><div class="wrap">
  <div class="kopf"><h2>{t['art_h']}</h2><p class="lead">{t['art_lead']}</p></div>
  <ul class="beitraege">{art}</ul>
  <a class="btn btn-line" href="{ARTIKEL_ALLE}" target="_blank" rel="noopener noreferrer">{t['art_alle']}</a>
</div></section>
<section class="section podcast" id="podcast"><div class="wrap">
  <ul class="reihen">{li}</ul>
</div></section>
<section class="section mist"><div class="wrap frage"><div><h2>{t['pub_frage_h']}</h2><p class="lead">{t['pub_frage']}</p></div>
  <a class="btn btn-navy" href="mailto:{MAIL}?subject={t['pub_betreff'].replace(' ', '%20')}">{ic('mail')}{t['pub_frage_btn']}</a></div></section>
''' + aufruf(l)


def karriere(l):
    t = T[l]
    li = ''.join(f'<li><h2>{a}</h2><p>{b}</p></li>' for a, b in t['kar'])
    return '<main id="inhalt">\n' + kopfbild(t['kar_h'], t['kar_lead']) + f'''<section class="section"><div class="wrap">
  <ul class="reihen">{li}</ul>
</div></section>
<section class="section mist"><div class="wrap frage"><div><h2>{t['kar_so_h']}</h2><p class="lead">{t['kar_so']}</p></div>
  <a class="btn btn-navy" href="mailto:{MAIL}?subject={t['kar_betreff']}">{ic('mail')}{t['kar_btn']}</a></div></section>
'''


def kontakt(l):
    t, f = T[l], T[l]['f']
    werte = [w for _, w in GEBIETE] + ['Sonstiges']
    marken = [k for k, _ in GEBIETE] + ['']
    themen = ''.join(f'<option value="{w}" data-marke="{m}">{x}</option>' for w, m, x in zip(werte, marken, f['themen']))
    quellen = ''.join(f'<option value="{w}">{x}</option>' for w, x in zip(QUELLEN, f['quellen']))
    spr = ''.join(f'<option lang="{x}"' + (' selected' if x == l else '') + f'>{NAMEN[x]}</option>' for x in SPRACHEN)
    return '<main id="inhalt">\n' + kopfbild(t['kon_h'], t['kon_lead'] + ' ' + t['kon_lead2']) + f'''<section class="section mist"><div class="wrap kontakt">
  <form id="form" novalidate data-s1="{f['s1']}" data-s2="{f['s2']}" data-s3="{f['s3']}" data-s4="{f['s4']}">
    <div class="f"><label for="name">{f['name']}</label><input id="name" name="name" autocomplete="name" required data-err="{f['name_e']}"><p class="err" id="name-e"></p></div>
    <div class="row">
      <div class="f"><label for="email">{f['mail']}</label><input id="email" name="email" type="email" inputmode="email" autocomplete="email" required data-err="{f['mail_e']}"><p class="err" id="email-e"></p></div>
      <div class="f"><label for="telefon">{f['tel']} <i>{f['opt']}</i></label><input id="telefon" name="telefon" type="tel" autocomplete="tel"></div>
    </div>
    <div class="row">
      <div class="f"><label for="thema">{f['thema']}</label><select id="thema" name="rechtsgebiet" required data-err="{f['thema_e']}"><option value="">{f['wahl']}</option>{themen}</select><p class="err" id="thema-e"></p></div>
      <div class="f"><label for="sprache">{f['sprache']}</label><select id="sprache" name="sprache">{spr}</select></div>
    </div>
    <div class="f"><label for="nachricht">{f['text']}</label><textarea id="nachricht" name="nachricht" rows="6" required data-err="{f['text_e']}"></textarea><p class="err" id="nachricht-e"></p></div>
    <div class="f"><label for="quelle">{f['quelle']} <i>{f['opt']}</i></label><select id="quelle" name="quelle">{quellen}</select></div>
    <div class="f"><div class="check"><input type="checkbox" id="ds" name="datenschutz" required data-err="{f['ds_e']}"><label for="ds">{f['ds']}</label></div><p class="err" id="ds-e"></p></div>
    <button class="btn btn-navy" type="submit">{f['senden']}</button>
    <p class="status" id="status" role="status"></p>
  </form>
  {wege(l)}
</div></section>
'''


BAU = dict(start=start, gebiete=gebiete, team=team, stimmen=stimmen, publikationen=publikationen, karriere=karriere, kontakt=kontakt)


def schreib(pfad, text):
    f = ROOT / pfad.lstrip('/')
    if pfad.endswith('/'):
        f = f / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding='utf-8', newline='\n')


def main():
    for l in SPRACHEN:
        assert set(T[l]) == set(T['de']), (l, set(T[l]) ^ set(T['de']))
        for s in SEITEN:
            schreib(PFAD[l][s], kopf(l, s) + BAU[s](l) + fuss(l, s))
    for l in ('en', 'ru', 'pt'):  # alte Adressen vom 22.12.2026
        z = PFAD[l]['start']
        schreib(f'/{l}.html', f'<!DOCTYPE html>\n<html lang="{l}"><head><meta charset="UTF-8"><title>Zhdanov Kanzlei</title><link rel="canonical" href="{HOST}{z}"><meta http-equiv="refresh" content="0; url={z}"></head><body><p><a href="{z}">Zhdanov Kanzlei</a></p></body></html>\n')
    nf = kopf('de', 'start').replace('<title>' + T['de']['titel']['start'], '<title>Seite nicht gefunden | Zhdanov Kanzlei').replace('class="s-start"', 'class="s-404"')
    nf = re.sub(r'<link rel="(canonical|alternate)".*?>\n|<script type="application/ld.*?</script>\n', '', nf).replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"')
    schreib('/404.html', nf + '<main id="inhalt">\n' + kopfbild('Diese Seite gibt es nicht', 'Vielleicht hat sich die Adresse geändert.', '<p class="acts"><a class="btn btn-white" href="/">Zur Startseite</a></p>') + fuss('de', '404'))
    urls = ''
    for l in SPRACHEN:
        for s in SEITEN:
            urls += f'  <url>\n    <loc>{HOST}{PFAD[l][s]}</loc>\n' + ''.join(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{HOST}{PFAD[x][s]}"/>\n' for x in SPRACHEN) + '  </url>\n'
    for s in ('impressum', 'datenschutz'):
        urls += f'  <url>\n    <loc>{HOST}/{s}.html</loc>\n  </url>\n'
    schreib('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
    print('gebaut:', len(SPRACHEN) * len(SEITEN), 'Seiten')


if __name__ == '__main__':
    main()
