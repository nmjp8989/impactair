"""Home and Benefits rebuilt from the supplied desktop compositions."""
from design_common import icon, campaign_image, campaign_hero, stats, button, strip


HOME_BODY = '<div class="reference-page home-reference">' + campaign_hero(
    'home-hero', 626, 350, 'People walking toward a WestJet inflatable billboard at Toronto Ribfest.',
    'MASSIVE<br>BRAND<br><em>EXPOSURE.</em>',
    'Large-format inflatable billboards that put your brand in front of millions at Ontario’s biggest festivals and events.',
    cls='home-ref-hero', kicker='TURN LIVE EVENTS INTO',
    actions=button('Request a Quote','contact.html#quote')+button('Explore Solutions','advertising-solutions.html',True),
) + stats('home-ref-stats', festival_label='TARGET<br>FESTIVALS', audience='7 MILLION+', audience_label='PROJECTED ATTENDEES') + '''<section class="home-ref-features ref-wrap" aria-label="Why ImpactAir">''' + ''.join(
    f'<article>{icon(i)}<div><h2>{h}</h2><p>{p}</p></div></article>' for i,h,p in [
      ('eye','High Visibility','Giant, attention-grabbing presence.'),
      ('users','Large Audiences','Reach more people at bigger events.'),
      ('calendar','Event Ready','Delivered, set up and taken down for you.'),
      ('layers','Custom Branding','Bold, fully branded designs that get noticed.'),
    ]) + '''</section>
  <section class="home-ref-position"><div class="home-ref-position-inner">
    <div class="home-ref-position-copy"><h2>Advertising That<br>Stands Above<br>the Crowd.</h2><strong>One of the largest forms<br>of on-site festival advertising.</strong><p>Our supersized inflatable billboards, available in formats up to 40 feet wide, deliver a commanding brand presence in high-traffic festival environments.</p></div>''' + campaign_image('home-toronto',613,259,'A Toronto Events inflatable billboard above a festival crowd beside the Toronto skyline','home-ref-position-photo') + '''
  </div></section>
  <section class="home-ref-solutions" id="solutions"><div class="ref-wrap"><h2>Solutions for Every Event</h2><div class="home-ref-solutions-grid">''' + ''.join(
      f'<a class="home-ref-solution" href="{url}">{campaign_image(asset,w,160,alt)}<span>{title}{icon("arrow-right")}</span></a>'
      for asset,w,title,url,alt in [
        ('home-festival',319,'Festivals &amp; Concerts','why-festivals.html','An illuminated Music Festival billboard next to a concert stage'),
        ('home-activation',310,'Brand Activations','advertising-solutions.html#brand-activations','A branded inflatable billboard at a busy outdoor activation'),
        ('home-corporate',314,'Corporate Events','advertising-solutions.html#corporate-events','A blue conference billboard at a corporate event'),
      ]) + '''</div></div></section>
  <section class="home-ref-process"><div class="ref-wrap"><h2>How It Works</h2><ol>''' + ''.join(
    f'<li><span class="home-ref-step-icon">{icon(i)}</span><div><h3><span>{n}</span> {title}</h3><p>{copy}</p></div>{icon("arrow-right") if n<3 else ""}</li>'
    for n,i,title,copy in [
      (1,'calendar','Plan','Tell us about your event, location and goals.'),
      (2,'pencil','Customize','Create a bold inflatable with your brand and message.'),
      (3,'rocket','Launch','We deliver, set up and take down, so you can focus on your event.'),
    ]) + '''</ol></div></section>''' + f'''<section class="campaign-closing home-ref-cta">
    <div class="ref-wrap home-closing-grid"><img src="assets/campaign/impactair-wordmark.webp" width="220" height="40" alt="ImpactAir" loading="lazy">
    <div><h2>BE SEEN WHERE THE CROWDS ARE.</h2><p>Large-format inflatable billboard advertising that connects brands with audiences at Ontario’s biggest festivals and live events.</p>
    {button('Plan Your 2027 Media Campaign', 'request-a-quote.html?interest=2027#quote')}</div></div></section></div>'''



BENEFIT_ROWS = [
    ('lightbulb','Illuminated','Can be illuminated at night to reflect a new creative message and keep your brand visible <strong>24/7.</strong>','benefits-illuminated',502,148,'A brightly illuminated Brand Activation billboard at a night festival'),
    ('eye','High Visibility','Everyone will notice it! We select the best possible location at each festival to position inflatable billboards for maximum exposure.','benefits-visibility',521,151,'A Toronto Events inflatable billboard above a daytime festival crowd'),
    ('route','Mobility','Demographically and geographically target your audience at festivals you know they will attend.','benefits-mobility',525,148,'An IMPACTAIR inflatable display transported on a truck'),
    ('indoor','Indoor','Great for indoor events such as trade shows, conferences, concerts and sporting events.','benefits-indoor',529,144,'An IMPACTAIR Trade Show billboard inside an exhibition hall'),
]

BENEFITS_BODY = '<div class="reference-page benefits-reference">' + campaign_hero(
    'benefits-hero',559,329,'An illuminated inflatable billboard above a festival crowd at night.','THE BENEFITS OF<br>ADVERTISING<br>WITH <em>IMPACTAIR</em>',
    'Powerful, flexible and high-visibility<br>solutions that put your brand<br>in front of massive audiences.',
    cls='benefits-ref-hero', kicker='WHY CHOOSE IMPACTAIR?', crowd=('benefits-crowd',1024,40),
) + '<section class="benefits-ref-band">' + strip([
    ('target','BIG<br>EXPOSURE'),('users','LARGE<br>AUDIENCES'),('pin','PREMIUM<br>LOCATIONS'),('calendar','FLEXIBLE<br>RENTALS'),('growth','MEASURABLE<br>IMPACT')
]) + '</section><section class="benefits-ref-rows" aria-label="Advertising benefits">' + ''.join(
    f'<article class="benefits-ref-row"><div class="benefits-ref-row-inner"><div class="benefits-ref-icon">{icon(i)}</div><div class="benefits-ref-copy"><h2>{title}</h2><p>{copy}</p></div>{campaign_image(asset,w,h,alt,"benefits-ref-photo")}</div></article>'
    for i,title,copy,asset,w,h,alt in BENEFIT_ROWS
) + f'''<article class="benefits-ref-row benefits-ref-size"><div class="benefits-ref-row-inner"><div class="benefits-ref-icon">{icon('expand')}</div><div class="benefits-ref-copy"><h2>Super Size Billboard</h2><p><strong>40 ft × 22 ft</strong> overall, with a large-format canvas that puts your brand above the crowd.</p><a href="artwork-specifications.html">View artwork specifications</a></div><div class="benefits-ref-dimensions" role="img" aria-label="A large inflatable billboard measuring 40 feet wide and 22 feet high overall"><div class="benefits-ref-width"><span>40 FT</span></div>{campaign_image('benefits-large',331,133,'','benefits-ref-size-photo')}<div class="benefits-ref-height"><span>22 FT</span></div></div></div></article>
</section>
<section class="benefits-ref-campaign"><div class="benefits-ref-campaign-label"><strong>2027</strong><span>FESTIVAL<br>CAMPAIGN</span></div>''' + stats() + '</section></div>'


HOME_BENEFITS_REFERENCE = {
    'index.html': {'title':'Inflatable Billboard Advertising in Ontario','description':'Turn live events into massive brand exposure with IMPACTAIR inflatable billboards at Ontario festivals and events.','custom_layout':True,'extra_css':'assets/home-benefits-reference.css','body':HOME_BODY},
    'benefits.html': {'title':'The Benefits of Advertising with IMPACTAIR','description':'Illumination, high visibility, mobility, indoor placements and super-size inflatable billboards for Ontario festival advertising.','custom_layout':True,'extra_css':'assets/home-benefits-reference.css','body':BENEFITS_BODY},
}
