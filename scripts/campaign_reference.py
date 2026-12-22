"""Additional layouts provided in the updated ImpactAir mockups."""
from design_common import button, campaign_image, icon, stats
from support_reference import _plain_banner, _page


def feature_rows(items, badges=False):
    return '<div class="campaign-rows">' + ''.join(
        f'<article><span class="{"campaign-badge" if badges else "campaign-row-icon"}">{icon(symbol)}</span><div><h3>{title}</h3><p>{copy}</p></div></article>'
        for symbol, title, copy in items
    ) + '</div>'


def checklist(items):
    return '<ul class="campaign-checklist">' + ''.join(
        f'<li>{icon("check-circle")}<span>{text}</span></li>' for text in items
    ) + '</ul>'


DESIGN_TIPS = [
    ('text', 'Use Large, Bold Fonts', 'Ensure your message is readable from far away.'),
    ('image', 'Use High-Contrast Colours', 'For maximum visibility.'),
    ('layers', 'Keep It Simple', 'Avoid excessive text and details.'),
    ('target', 'Include a Strong CTA', 'Such as “Visit Us”, “Shop Now” or “Know More”.'),
]

GUIDELINES_BODY = (
    _plain_banner('ADVERTISING<br><em>GUIDELINES</em>', 'To ensure the best results, please follow<br>our advertising guidelines for your campaign.')
    + f'''<div class="campaign-wrap guide-layout">
      <section class="guide-panel"><h2>Design Specifications</h2><div>{icon("pdf")}{checklist([
          '<strong>File Format:</strong> PDF, AI, EPS',
          '<strong>Resolution:</strong> 300 DPI (or higher)',
          '<strong>Colour Mode:</strong> CMYK',
          '<strong>Size:</strong> High resolution at actual size',
      ])}</div></section>
      <section class="guide-lead"><h2>KEEP IT BOLD,<br><em>CLEAR &amp; SIMPLE</em></h2><p>Your message should be easy to read from a distance and make an impact.</p></section>
      <section class="guide-panel guide-tips"><h2>Artwork Guidelines</h2>{feature_rows(DESIGN_TIPS, badges=True)}</section>
      <section class="guide-panel guide-reference"><h2>Billboard Area Reference</h2>
        <figure class="guide-diagram">
          <figcaption>Up to 40 ft. wide</figcaption>
          {campaign_image('guidelines-billboard',502,307,'Black inflatable billboard frame with a white display area for the brand message.')}
        </figure>
        <a href="artwork-specifications.html">See exact print dimensions and submission requirements {icon("arrow-right")}</a>
      </section>
    </div>
    <div class="campaign-wrap guide-checklists">
      <section><h2>Campaign Tips</h2>{checklist(['Keep your logo prominent', 'Highlight your key offer', 'Use simple, powerful visuals', 'Include a clear call to action'])}</section>
      <section><h2>File Requirements</h2>{checklist(['High-resolution PDF or AI for design review', '300 DPI minimum', 'CMYK colour mode', 'Include all fonts or convert to outlines'])}</section>
      <section><h2>Important Notes</h2>{checklist(['Avoid small text or fine details', 'Avoid busy backgrounds', 'Ensure strong contrast', 'Follow size and format guidelines'])}</section>
    </div>
    <section class="campaign-closing"><div class="ref-wrap"><h2>YOUR MESSAGE. <em>OUR IMPACT.</em></h2></div></section>'''
)

QUOTE_FEATURES = [
    ('megaphone', 'High Visibility', 'A giant, attention-grabbing presence.'),
    ('users', 'Large Audiences', 'Reach thousands at Ontario’s biggest events and festivals.'),
    ('calendar', 'Event Ready', 'Delivered, set up and taken down for you.'),
    ('layers', 'Custom Branding', 'Bold, fully branded designs that get noticed.'),
    ('growth', 'Measurable Impact', 'Build awareness, drive traffic and grow your brand.'),
]

QUOTE_OPTIONS = [
    ('festival-advertising', 'Festival Advertising'),
    ('billboards', 'Inflatable Billboard Rental'),
    ('event-branding', 'Event Branding'),
    ('multi-event', 'Multi-Event Campaign'),
    ('agency', 'Agency / Media Buyer'),
    ('media-proposal', '2027 Media Proposal'),
    ('other', 'Other Enquiry'),
]


def field(name, label, *, type_='text', autocomplete='', required=True, wide=False, limit=160):
    return (f'<label{" class=campaign-field-wide" if wide else ""}><span>{label}'
            f'{" <b aria-hidden=true>*</b>" if required else ""}</span>'
            f'<input name="{name}" type="{type_}" maxlength="{limit}"'
            f'{f" autocomplete={autocomplete}" if autocomplete else ""}{" required" if required else ""}></label>')


QUOTE_FORM = f'''<form class="quote-form campaign-quote-form" id="quote" action="#quote" method="post" data-email="info@impactair.ca" data-subject="IMPACTAIR campaign quote request">
  <h2>Get a Quote</h2>
  <div class="campaign-quote-fields">
    {field('name', 'Full Name', autocomplete='name')}
    {field('company', 'Company / Organization', autocomplete='organization', required=False)}
    {field('email', 'Email Address', type_='email', autocomplete='email', limit=254)}
    {field('phone', 'Phone Number', type_='tel', autocomplete='tel', limit=40, required=False)}
    <label class="campaign-field-wide"><span>Campaign Type</span>
      <select name="interest"><option value="">Select a campaign type</option>{''.join(f'<option value="{value}">{label}</option>' for value,label in QUOTE_OPTIONS)}</select>
    </label>
    {field('event-name', 'Event / Festival Name (if applicable)', required=False, wide=True)}
    {field('city', 'Event Location (City)', autocomplete='address-level2', required=False)}
    {field('event-date', 'Event Dates', required=False)}
    <label class="campaign-field-wide"><span>Tell Us About Your Campaign <b aria-hidden="true">*</b></span>
      <textarea name="project" rows="4" maxlength="4000" placeholder="e.g. goals, target audience, timeline, branding, etc." required></textarea>
    </label>
  </div>
  <label><input type="checkbox" style="width:auto" name="consent" value="yes" required> I agree to be contacted about my enquiry.</label>
  <input type="hidden" name="website2">
  <button class="ref-button campaign-quote-submit" type="submit">Send Request {icon("arrow-right")}</button>
  <p class="campaign-quote-note">{icon("lock")}<span>Your enquiry goes to IMPACTAIR administrators. We will email you a confirmation. <a href="privacy-policy.html">Privacy Policy</a></span></p>
  <p class="form-status" id="quote-status" role="status"></p>
</form>'''

QUOTE_BODY = (
    _plain_banner('REQUEST A<br><em>CAMPAIGN QUOTE</em>', 'Tell us about your event or campaign and our team<br>will provide a customized quote.')
    + f'''<div class="campaign-wrap campaign-quote-layout">
      <aside><h2>Why Advertise<br>with IMPACT<em>AIR</em>?</h2>{feature_rows(QUOTE_FEATURES, badges=True)}</aside>
      {QUOTE_FORM}
    </div>
    <section class="campaign-wrap campaign-quote-reasons" aria-label="Campaign support">
      {feature_rows([('target','Quick Response','We’ll get back to you within 1 business day.'),
                     ('layers','Custom Solutions','Tailored to your event, audience and goals.'),
                     ('handshake','Expert Support','From planning to on-site execution.')])}
    </section>
    <section class="campaign-closing"><div class="ref-wrap"><h2>LARGE-FORMAT EVENT ADVERTISING<br>FOR <em>MAXIMUM BRAND IMPACT.</em></h2></div></section>'''
)

RESEARCH_METRICS = [
    ('58%', 'say brands are easier to notice at live events than in other advertising.'),
    ('56%', 'say brands they see at live events are more likely to stick in their memory.'),
    ('74%', 'made a purchase decision after interacting with a brand at a live event.'),
    ('87%', 'took some form of action after seeing or interacting with a brand at a live event.'),
]

RESEARCH_BENEFITS = [
    ('users', 'Reach Large Audiences', 'High foot traffic and extended dwell time.'),
    ('target', 'Boost Brand Engagement', 'Connect with a younger, highly engaged audience.'),
    ('pin', 'Target Strategically', 'Select festivals by region, audience and market goals.'),
    ('megaphone', 'Build Lasting Recall', 'Associate your brand with positive, memorable experiences.'),
]

RESEARCH_BODY = (
    _plain_banner('RESEARCH &amp; INSIGHTS', 'The business case for advertising at festivals.')
    + f'''<section class="campaign-wrap research-metrics">
      <h2>WHY FESTIVAL ADVERTISING WORKS</h2>
      <p>Research shows that live events create higher brand visibility, stronger engagement and real consumer action.</p>
      <div>{''.join(f'<article><strong>{value}</strong><p>{copy}</p></article>' for value,copy in RESEARCH_METRICS)}</div>
      <p class="research-source">Source: <a href="https://www.aeg-international.com/zh/press-centre/the-live-effect-aeg-research-reveals-how-live-entertainment-turns-attention-into-action">AEG Global Partnerships, The Live Effect 2026</a>. Survey of 12,098 adults across the US, UK, France and Germany.<br>The study measured consumer responses to live-event marketing.</p>
    </section>
    <section class="campaign-wrap campaign-split research-benefits">
      <div><h2 class="support-slash">KEY BENEFITS<br>FOR YOUR BRAND</h2>{feature_rows(RESEARCH_BENEFITS, badges=True)}</div>
      {campaign_image('research-billboard',582,442,'A navy inflatable billboard above a Toronto festival crowd.')}
    </section>
    {stats('research-stats')}
    <section class="campaign-closing campaign-closing-light">{button('Request a Media Proposal', 'request-a-quote.html?interest=media-proposal#quote')}</section>'''
)

PRESS_BODY = (
    _plain_banner('PRESS <em>RELEASE</em>', 'ImpactAir campaign news and media enquiries.')
    + f'''<article class="campaign-wrap campaign-press">
      <h2>2027 Festival Advertising Opportunities</h2>
      <p>For the June through September 2027 campaign, advertisers can compare 102 festivals across 46 Ontario communities. Each placement requires confirmation. Large-format inflatable billboards give advertisers a high-visibility presence at outdoor festivals and live events.</p>
      <p>ImpactAir works with advertisers and media agencies on event selection, custom branding, delivery, setup and removal.</p>
      {button('Explore 2027 Festival Opportunities', 'festivals.html')}
      <h2>Media Enquiries</h2>
      <p>For campaign information, contact <a href="mailto:info@impactair.ca?subject=ImpactAir%20media%20enquiry">info@impactair.ca</a>.</p>
    </article>'''
)

CAMPAIGN_REFERENCE = {
    'advertising-guidelines.html': _page('Advertising Guidelines', 'Design billboard artwork for visibility with bold type, strong contrast and a clear call to action.', GUIDELINES_BODY, 'campaign-guidelines'),
    'request-a-quote.html': _page('Request a Campaign Quote', 'Tell ImpactAir about your event or festival advertising campaign and request a tailored quote.', QUOTE_BODY, 'campaign-quote'),
    'research-insights.html': _page('Research & Insights', 'Explore research on brand awareness, engagement and purchase decisions at live events.', RESEARCH_BODY, 'campaign-research'),
    'press-release.html': _page('Press Release', 'ImpactAir 2027 festival advertising and media contact information.', PRESS_BODY, 'campaign-media'),
}

