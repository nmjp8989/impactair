"""The agency campaign page and services."""
from design_common import button, campaign_hero, icon, stats, strip


SERVICES = [
    ('target', 'Strategic Media Planning', 'Customized programs based on your client’s objectives, audience and budget.'),
    ('pin', 'Targeted Coverage', 'Reach diverse audiences at high-traffic festivals across key markets.'),
    ('building', 'Full-Service Execution', 'Production, delivery, installation and removal handled by our team.'),
    ('growth', 'Campaign Reporting', 'Post-campaign photos, location details and estimated event attendance.'),
]

BODY = f'''
<div class="reference-page campaign-agency">
  {campaign_hero('agency-hero',527,476,'A blue and pink illuminated inflatable billboard at a Toronto night festival.', 'ADVERTISING<br>AGENCIES &amp;<br><em>MEDIA BUYERS</em>', 'Your large-format out-of-home partner for high-impact festival and event campaigns.', cls='campaign-agency-hero', crowd=('agency-crowd',1024,160))}
  {stats('campaign-agency-stats', festival_label='TARGET<br>FESTIVALS', audience='7 MILLION+', audience_label='PROJECTED<br>ATTENDEES')}
  <section class="campaign-split campaign-wrap campaign-agency-services">
    <div><h2>ONE MEDIA<br>PARTNER.<br>MULTIPLE<br><em>FESTIVALS.</em></h2><p>We work with media agencies and brand teams to plan, execute and measure high-visibility festival campaigns across Ontario.</p></div>
    <div class="campaign-rows">
      {''.join(f'<article><span class="campaign-badge">{icon(symbol)}</span><div><h3>{title}</h3><p>{copy}</p></div></article>' for symbol,title,copy in SERVICES)}
    </div>
  </section>
  <section class="campaign-wrap campaign-agency-ideal"><h2>IDEAL FOR</h2>{strip([
      ('megaphone','Brand<br>Awareness'), ('rocket','Product<br>Launches'),
      ('store','New<br>Store Openings'), ('users','Multi-Event<br>Programs')
  ])}</section>
  <section class="campaign-closing">
    <div class="ref-wrap"><h2>YOUR CLIENTS. OUR MEDIA PLATFORM.<br><em>GREATER IMPACT.</em></h2>
      <p>Partner with IMPACTAIR to bring large-format outdoor advertising into your clients’ 2027 media plans.</p>
      {button('Request a Customized Media Proposal', 'request-a-quote.html?interest=agency#quote')}</div>
  </section>
</div>
'''

AGENCY_REFERENCE = {
    'for-advertising-agencies.html': {
        'title': 'Advertising Agencies & Media Buyers',
        'description': 'Plan and measure large-format festival advertising campaigns across Ontario with ImpactAir.',
        'custom_layout': True,
        'body': BODY,
    },
}
