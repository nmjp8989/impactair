#!/usr/bin/env python3
"""Generate the static, GitHub Pages-ready ImpactAir website (no dependencies)."""
from pathlib import Path
from html import escape
from hashlib import sha256
import re
import shutil
from main_pages import MAIN_PAGES, icon
from support_pages import SUPPORT_PAGES
from about_reference import ABOUT_REFERENCE
from home_benefits_reference import HOME_BENEFITS_REFERENCE
from festival_reference import FESTIVAL_REFERENCE
from support_reference import SUPPORT_REFERENCE
from agency_reference import AGENCY_REFERENCE
from campaign_reference import CAMPAIGN_REFERENCE
from design_common import icon as campaign_icon

ROOT = Path(__file__).resolve().parents[1]
PAGES = {**MAIN_PAGES, **SUPPORT_PAGES, 'about.html': ABOUT_REFERENCE,
         **HOME_BENEFITS_REFERENCE, **FESTIVAL_REFERENCE, **SUPPORT_REFERENCE, **AGENCY_REFERENCE, **CAMPAIGN_REFERENCE}
QUOTE_ROUTE = 'request-a-quote.html#quote'
ORIGIN = 'https://nmjp8989.github.io/impactair/'
ABOUT_REVISION = sha256(
    (ROOT/'scripts/about_reference.py').read_bytes()
    + (ROOT/'assets/impactair.css').read_bytes()
    + ((ROOT/ABOUT_REFERENCE['extra_css']).read_bytes() if ABOUT_REFERENCE.get('extra_css') else b'')
).hexdigest()[:12]


def asset_url(path):
    """Changed assets receive a fresh URL instead of reusing cached styling."""
    revision = sha256((ROOT/path).read_bytes()).hexdigest()[:12]
    return f'{path}?v={revision}'


def brand():
    return '<a class="brand" href="index.html" aria-label="IMPACTAIR home"><img class="brand-logo" src="assets/campaign/impactair-wordmark.webp" width="220" height="40" alt=""></a>'


def navlink(path, label, current):
    active = ' aria-current="page"' if path == current else ''
    href = f'{path}?v={ABOUT_REVISION}' if path == 'about.html' else path
    return f'<a href="{href}"{active}>{label}</a>'


def header(current):
    festivals = [('festival-categories.html','Festival Categories'), ('why-festivals.html','Why Festivals?')]
    resources = [('research-insights.html','Research &amp; Insights'), ('advertising-guidelines.html','Advertising Guidelines'), ('artwork-specifications.html','Artwork Specifications'), ('about.html','About ImpactAir'), ('contact.html','Contact Us')]
    if current == '2027-festival-opportunities.html':
        current = 'festivals.html'
    def dropdown(label, items):
        active = ' is-current' if current in [path for path,_ in items] else ''
        return f'<details class="more{active}"><summary>{label} {icon("chevron-down")}</summary><div class="more-panel">'+''.join(navlink(*x,current) for x in items)+'</div></details>'
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap header-inner">{brand()}
  <button class="menu-toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="site-nav" hidden>{icon('menu')}{icon('close')}</button>
  <nav class="site-nav" id="site-nav" aria-label="Main navigation">
    {navlink('index.html','Home',current)}
    {navlink('benefits.html','Benefits',current)}
    {dropdown('Festivals',festivals)}
    {navlink('audience-intelligence/','Audience Intelligence™',current)}
    {navlink('for-advertising-agencies.html','For Agencies',current)}
    {dropdown('Resources',resources)}
    <a class="button nav-quote" href="{QUOTE_ROUTE}">Request a Quote</a>
  </nav>
  <a class="button header-quote" href="{QUOTE_ROUTE}">Request a Quote {icon('arrow-right')}</a>
</div></header>'''


def footer(current):
    groups = {
        'ImpactAir': [('about.html','About'), ('contact.html','Contact Us'), ('careers.html','Careers'), ('press-release.html','Press Release')],
        'Resources': [('research-insights.html','Research &amp; Insights'), ('advertising-guidelines.html','Advertising Guidelines'), ('artwork-specifications.html','Artwork Specifications'), ('faq.html','FAQ')],
        'Campaigns': [('https://impactair.hollowgoose1.chatgpt.site/research-insights#market-guides','Ontario markets'), ('https://impactair.hollowgoose1.chatgpt.site/for-advertising-agencies#industry-guides','Industry guides'), ('festivals.html','2027 Festival Opportunities'), ('audience-intelligence/','Audience Intelligence™'), (QUOTE_ROUTE,'Request a Quote')]
    }
    columns = ''.join(f'<nav aria-label="Footer {name}"><strong>{name}</strong>' + ''.join(navlink(*item,current) for item in items) + '</nav>' for name,items in groups.items())
    return f'''<footer class="site-footer ia-footer">
  <div class="ia-links"><div>{brand()}
  <address>
    <a href="https://www.google.com/maps/search/?api=1&amp;query=4+Robert+Speck+Parkway,+Mississauga,+ON+L4Z+1S1">4 Robert Speck Parkway, 15th Floor, Unit 3<br>Mississauga, ON L4Z 1S1</a>
    <a href="mailto:info@impactair.ca">info@impactair.ca</a>
    <a href="tel:+14165765167">416-576-5167</a>
  </address></div>{columns}</div>
  <div class="ia-legal">© ImpactAir {navlink('privacy-policy.html','Privacy Policy',current)} {navlink('terms-of-use.html','Terms of Use',current)}</div>
</footer>'''


def planning(path):
    if path == 'index.html':
        return '''<section class="ia-planning"><div><h2>Compare 102 festival opportunities</h2>
        <p>Historical attendance estimates across 46 Ontario communities add up to 14,260,629 visits, including repeat visits. We confirm each 2027 placement individually.</p>
        <a class="button" href="https://impactair-planner.naam-jap.workers.dev/demo">Try Live Demo</a>
        <a class="ia-login" href="https://impactair-planner.naam-jap.workers.dev/login">Sign In</a></div></section>'''
    if path == 'research-insights.html':
        return '''<section class="ia-planning"><div><h2>Compare Ontario advertising markets</h2><p>Explore 46 communities by region. Use local census profiles to understand residents, then check festival attendance separately.</p><a class="button" href="https://impactair.hollowgoose1.chatgpt.site/research-insights#market-guides">Browse Ontario markets</a></div></section>'''
    if path == 'for-advertising-agencies.html':
        return '''<section class="ia-planning"><div><h2>From brief to proposal</h2><p>Choose a client industry, compare festival dates and build a sample media plan.</p><a class="button" href="https://impactair-planner.naam-jap.workers.dev/demo?tab=planner">Try Live Demo</a><a class="ia-login" href="https://impactair.hollowgoose1.chatgpt.site/for-advertising-agencies#industry-guides">Browse industry guides</a></div></section>'''
    return ''


def hero(data):
    variant = data.get('hero', 'page')
    actions = ''.join(f'<a class="button {kind}" href="{url}">{label}</a>' for label,url,kind in data.get('actions', []))
    photo = variant in ('home','compact','opportunities')
    media = '<div class="hero-media"><img src="assets/hero-festival.webp" srcset="assets/hero-festival-768.webp 768w, assets/hero-festival-1280.webp 1280w, assets/hero-festival.webp 1672w" sizes="(max-width: 700px) 680px, 1100px" width="1672" height="941" alt="A navy IMPACTAIR inflatable billboard above a Toronto festival crowd at sunset" fetchpriority="high" decoding="async"></div>' if photo else ''
    return f'''<section class="ia-hero hero-{variant}">{media}<div class="wrap hero-inner"><div class="hero-copy">
      <p class="eyebrow">{data.get('kicker','')}</p><h1>{data['heading']}</h1><p class="hero-intro">{data['intro']}</p>
      {'<div class="hero-actions">'+actions+'</div>' if actions else ''}
    </div></div></section>'''


def document(path, data):
    title = data['title'] + (' | IMPACTAIR' if not data['title'].endswith('IMPACTAIR') else '')
    canonical = data.get('canonical', '' if path == 'index.html' else path)
    extra_head = ''
    if data.get('extra_css'):
        extra_head = f'\n  <link rel="stylesheet" href="{asset_url(data["extra_css"])}">'
    html = f'''<!doctype html>
<html lang="en-CA"><head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#001c3e"><meta name="description" content="{escape(data['description'],quote=True)}">
  <title>{escape(title)}</title><link rel="canonical" href="{ORIGIN}{canonical}">
  <meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(data['description'],quote=True)}">
  <meta property="og:type" content="website"><meta property="og:image" content="{ORIGIN}assets/hero-festival.webp">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/impact-display.woff" as="font" type="font/woff" crossorigin>
  <link rel="stylesheet" href="{asset_url('assets/impactair.css')}"><link rel="stylesheet" href="{asset_url('assets/reference-pages.css')}"><script src="{asset_url('assets/impactair.js')}" defer></script>{extra_head}
  <link rel="stylesheet" href="{asset_url('assets/campaign-reference.css')}">
</head><body class="modern-site page-{path.removesuffix('.html')}">
{header(path)}
<main id="main">{'' if data.get('custom_layout') else hero(data)}{data['body']}{planning(path)}</main>
{footer(path)}
</body></html>
'''
    # A hidden mobile line break must still leave a word boundary.
    html = re.sub(r'(?<=\S)(<br\b[^>]*>)', r' \1', html)
    return re.sub(r'[ \t]+\n', '\n', quote_links(html))


def quote_links(html):
    return re.sub(r'href="contact\.html(\?[^"#]*)?#quote"', r'href="request-a-quote.html\1#quote"', html)


def main():
    for path, data in PAGES.items():
        (ROOT/path).write_text(document(path,data),encoding='utf-8')
    # Old inbound URLs keep working; the new navigation is the default experience.
    for name in ('faq.html',):
        p = ROOT/name
        if not p.exists():
            continue
        text = p.read_text()
        text = re.sub(r'<a class="skip-link"[^>]*>.*?</header>', header(name), text, flags=re.S)
        text = re.sub(r'<footer class="site-footer[^\"]*">.*?</footer>', lambda _: footer(name), text, flags=re.S)
        if 'assets/legacy-theme.css' not in text:
            text = text.replace('<link rel="stylesheet" href="assets/site.css">', '<link rel="stylesheet" href="assets/site.css">\n  <link rel="stylesheet" href="assets/legacy-theme.css">')
        text = text.replace('href="assets/logo.webp"','href="assets/favicon.svg"')
        text = re.sub(r'href="assets/legacy-theme.css[^\"]*"', f'href="{asset_url("assets/legacy-theme.css")}"', text)
        shared_styles = ('reference-pages.css', 'campaign-reference.css')
        for style in shared_styles:
            text = re.sub(rf'\s*<link rel="stylesheet" href="assets/{re.escape(style)}[^"]*">', '', text)
        styles = '\n'.join(f'  <link rel="stylesheet" href="{asset_url("assets/" + style)}">' for style in shared_styles)
        text = re.sub(r'\s*</head>', f'\n{styles}\n</head>', text, count=1)
        text = re.sub(r'src="assets/site.js[^\"]*"', f'src="{asset_url("assets/site.js")}"', text)
        p.write_text(quote_links(text), encoding='utf-8')
    # Staging directory is preview-only; GitHub Pages serves the checked-in root.
    dist=ROOT/'dist'
    dist.mkdir(exist_ok=True)
    for path in dist.glob('*.html'):
        if not (ROOT/path.name).exists():
            path.unlink()
    for path in ROOT.glob('*.html'):
        shutil.copy2(path,dist/path.name)
    shutil.copytree(ROOT/'assets',dist/'assets',dirs_exist_ok=True,ignore=shutil.ignore_patterns('source'))
    shutil.copytree(ROOT/'audience-intelligence',dist/'audience-intelligence',dirs_exist_ok=True)
    shutil.copy2(ROOT/'.nojekyll',dist/'.nojekyll')
    print(f'Built {len(list(dist.rglob("*.html")))} routes. Preview output: {dist}')


if __name__=='__main__':
    main()
