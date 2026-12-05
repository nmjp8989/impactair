"""Shared live components for the supplied desktop reference designs."""
from html import escape


def icon(name):
    return f'<svg class="ref-icon" aria-hidden="true" width="48" height="48"><use href="assets/reference-icons.svg#{name}"></use></svg>'


def photo(sheet, x, y, w, h, alt='', cls='', eager=False):
    """Show an original photographic region without resampling its pixels."""
    label = f' role="img" aria-label="{escape(alt, quote=True)}"' if alt else ' aria-hidden="true"'
    loading = 'eager' if eager else 'lazy'
    return (f'<div class="ref-photo {cls}" style="aspect-ratio:{w}/{h}"{label}>'
            f'<img src="assets/references/{sheet}.png" width="1024" height="1536" alt="" '
            f'loading="{loading}" decoding="async" style="width:{102400/w:.8f}%;left:{-100*x/w:.8f}%;top:0;transform:translateY({-100*y/1536:.8f}%)"></div>')


def campaign_image(asset, width, height, alt, cls='', *, eager=False):
    """Render a photographic crop at its original pixel dimensions."""
    priority = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="campaign-image {cls}" src="assets/campaign/{asset}.webp" '
            f'width="{width}" height="{height}" alt="{escape(alt, quote=True)}" '
            f'{priority} decoding="async">')


def campaign_hero(asset, width, height, alt, title, intro, *, cls='', kicker='', actions='', crowd=None):
    return f'''<section class="ref-hero campaign-hero {cls}" style="--hero-ratio:{height/1024:.8f};--hero-photo-width:{width/1024:.8%}">
      {campaign_image(*crowd, '', 'campaign-hero-crowd', eager=True) if crowd else ''}
      {campaign_image(asset, width, height, alt, 'campaign-hero-photo', eager=True)}
      <div class="ref-wrap"><div class="ref-hero-copy">
        {'<div class="ref-kicker">'+kicker+'</div>' if kicker else ''}
        <h1>{title}</h1><p>{intro}</p>
        {'<div class="ref-actions">'+actions+'</div>' if actions else ''}
      </div></div>
    </section>'''


def button(label, href, outline=False):
    return f'<a class="ref-button{" ref-button-outline" if outline else ""}" href="{escape(href, quote=True)}">{label}{icon("arrow-right")}</a>'


def hero(sheet, title, intro, y=54, h=340, cls='', kicker='', actions=''):
    pos = 100*y/(1536-h)
    return f'''<section class="ref-hero {cls}" style="--hero-ratio:{h/1024};--hero-sheet:url('references/{sheet}.png');--hero-size:{153600/h:.8f}%;--hero-y:{pos:.8f}%">
      <div class="ref-hero-art" aria-hidden="true"></div>
      <div class="ref-wrap"><div class="ref-hero-copy">
        {'<div class="ref-kicker">'+kicker+'</div>' if kicker else ''}
        <h1>{title}</h1><p>{intro}</p>
        {'<div class="ref-actions">'+actions+'</div>' if actions else ''}
      </div></div>
    </section>'''


def stats(cls='', festivals='50', festival_label='FESTIVALS', audience='7 MILLION', audience_label='PEOPLE'):
    return f'''<section class="ref-stats {cls}" aria-label="2027 festival campaign">
      <div class="ref-stats-inner">
        <div class="ref-stat ref-stat-festivals">{icon('calendar')}<div><strong>{festivals}</strong><span>{festival_label}</span></div></div>
        <div class="ref-stat ref-stat-audience">{icon('users')}<div><strong>{audience}</strong><span>{audience_label}</span></div></div>
        <div class="ref-stat ref-stat-season">{icon('calendar')}<div><span>JUNE – SEPTEMBER</span><strong>2027</strong></div></div>
      </div>
    </section>'''


def strip(items, cls=''):
    return '<div class="ref-strip '+cls+'">'+''.join(f'<div>{icon(i)}<span>{label}</span></div>' for i,label in items)+'</div>'


def cta(sheet, title, actions, y, h, cls=''):
    pos = 100*y/(1536-h)
    return f'''<section class="ref-cta {cls}" style="--cta-ratio:{h/1024};--cta-sheet:url('references/{sheet}.png');--cta-size:{153600/h:.8f}%;--cta-y:{pos:.8f}%">
      <div class="ref-cta-art" aria-hidden="true"></div><div class="ref-wrap"><div class="ref-cta-copy"><h2>{title}</h2><div class="ref-actions">{actions}</div></div></div>
    </section>'''
