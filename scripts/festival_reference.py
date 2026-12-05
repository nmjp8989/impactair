"""Festival pages reconstructed from the user's desktop references.

Typography and controls are live HTML. The photographs are native-resolution
regions of the supplied artwork; no screenshot text is used as page content.
"""
from design_common import icon, photo, hero, stats, button, strip, campaign_hero, campaign_image


def page(title, description, body, css='assets/festival-reference.css'):
    return {
        'title': title, 'description': description, 'custom_layout': True,
        'extra_css': css,
        'body': body,
    }


def heading(text, cls=''):
    return f'<h2 class="ref-title festival-section-title {cls}">{text}</h2>'


WHY_FESTIVALS = f'''
<div class="reference-page festival-reference why-reference">
  {campaign_hero('why-hero',495,424,'A navy inflatable billboard next to the CN Tower and a crowd at a Toronto festival.','WHY<br><em>FESTIVALS?</em>', 'Connect with large, engaged audiences through one of the largest forms of on-site advertising at festivals.', cls='why-hero', kicker='FESTIVALS', crowd=('why-crowd',1024,63))}
  <section class="campaign-split campaign-wrap why-platform">
    {heading('A POWERFUL<br>FESTIVAL<br><em>PLATFORM</em>')}
    <div class="campaign-rows">
      <article>{icon('users')}<div><h3>Reach the Right Audience</h3><p>Highly engaged, diverse and hard-to-reach consumers.</p></div></article>
      <article>{icon('calendar')}<div><h3>Extended Brand Exposure</h3><p>Hours of visibility in a high-energy, entertainment setting.</p></div></article>
      <article>{icon('handshake')}<div><h3>Cultural Relevance</h3><p>Align your brand with music, food and community experiences that resonate.</p></div></article>
    </div>
  </section>
  <section class="campaign-split campaign-wrap why-format">
    <div><h2>LARGE-FORMAT IMPACT</h2><strong>40 ft × 22 ft</strong><p>High-visibility inflatable billboards that command attention throughout the festival.</p></div>
    {campaign_image('why-music',591,336,'Music Festival billboard illuminated in magenta next to a concert stage.')}
  </section>
  {stats('why-stats', festivals='50+', audience='7 MILLION+', audience_label='PROJECTED ATTENDEES')}
  <section class="campaign-closing campaign-closing-light">{button('Request a Quote', 'request-a-quote.html?interest=festivals#quote')}</section>
</div>
'''


OPPORTUNITIES = [
    ('Taste of the Danforth', 'TASTE OF<br>THE DANFORTH', 'danforth', 'opportunities-danforth', 243, 'Crowds and vendor tents on a Toronto festival street.'),
    ('Beaches Jazz Fest', 'BEACHES<br>JAZZ FEST', 'beaches-jazz', 'opportunities-jazz', 241, 'A cheering crowd at an outdoor concert with a lit stage.'),
    ('Toronto Food Festival', 'TORONTO<br>FOOD FESTIVAL', 'toronto-food', 'opportunities-food', 243, 'Visitors at an outdoor food festival.'),
    ('Caribbean Festivals', 'CARIBBEAN<br>FESTIVALS', 'caribbean', 'opportunities-carnival', 245, 'A carnival performer in a colourful feathered costume.'),
]


def opportunity_cards():
    return '<div class="opportunity-cards">' + ''.join(
        f'''<a class="opportunity-card" href="request-a-quote.html?interest={key}#quote" aria-label="Enquire about {name}">
          {campaign_image(asset,width,181 if key == 'caribbean' else 182,alt,'opportunity-card-art')}
          <div class="opportunity-card-copy"><h3>{title}</h3><span class="opportunity-card-line" aria-hidden="true"></span></div>
        </a>'''
        for name, title, key, asset, width, alt in OPPORTUNITIES
    ) + '</div>'


COVERAGE = ['Toronto<br>(GTA)', 'Hamilton', 'Oakville', 'Burlington', 'Kitchener<br>&amp; More']
INCLUDED = [
    ('billboard', 'Inflatable<br>Billboards'),
    ('lightbulb', 'Illuminated<br>Options'),
    ('pin', 'Prime<br>Event Locations'),
    ('truck', 'Delivery,<br>Setup &amp; Removal'),
    ('users', 'On-Site<br>Support'),
]


OPPORTUNITIES_PAGE = f'''
<div class="reference-page opportunities-reference">
  {campaign_hero('opportunities-hero',495,402,'An inflatable billboard over a crowd at a Toronto festival.','FESTIVAL<br><em>OPPORTUNITIES</em>','Put your brand in front of millions at Ontario’s top festivals and events.', cls='opportunities-hero', kicker='2027', crowd=('opportunities-crowd',1025,70))}
  <div class="festival-content">
    {stats('opportunities-stats')}
    <section class="opportunities-featured" id="featured-festivals">
      {heading('FEATURED FESTIVAL OPPORTUNITIES')}
      {opportunity_cards()}
    </section>
    <section class="opportunities-coverage" aria-label="Event coverage across Ontario">
      <h2>{icon('pin')}<span>EVENT COVERAGE<br>ACROSS ONTARIO</span></h2>
      <ul>{''.join(f'<li>{icon("check-circle")}<span>{place}</span></li>' for place in COVERAGE)}</ul>
    </section>
    <section class="opportunities-included" aria-labelledby="included-heading">
      <h2 class="ref-title" id="included-heading">WHAT’S<br>INCLUDED?</h2>
      {strip(INCLUDED, 'opportunities-included-strip')}
    </section>
  </div>
  <section class="opportunities-final campaign-opportunities-final">
    {campaign_image('opportunities-skyline',167,188,'','opportunities-skyline')}
    {campaign_image('opportunities-sunset',1025,70,'','opportunities-sunset')}
    <div class="ref-wrap">
      <h2>SECURE YOUR<br>SPOT FOR THE<br><em>2027</em> FESTIVAL<br>SEASON.</h2>
      <div class="opportunities-final-actions">
        {button('Request a Quote', 'contact.html?interest=2027#quote')}
        <a class="ref-button ref-button-outline festival-list-link" href="contact.html?interest=festival-list#quote">{icon('calendar')}<span>Request Full Festival List</span></a>
      </div>
    </div>
  </section>
</div>
'''


CATEGORY_FEATURES = [
    ('users', 'Diverse<br>Audiences'),
    ('pin', 'High-Traffic<br>Locations'),
    ('megaphone', 'Premium<br>Brand Exposure'),
    ('trending-up', 'Measurable<br>Impact'),
]

CATEGORIES = [
    ('music', 'Music & Entertainment', 'MUSIC &amp;<br>ENTERTAINMENT', 'Concerts, live performances<br>and major summer events.', 'music', 16, 622, 488, 118, 'A cheering concert crowd beneath purple and blue stage lights.'),
    ('food', 'Food & Culinary', 'FOOD &amp;<br>CULINARY', 'Food festivals, street food<br>events and culinary experiences.', 'food', 521, 622, 488, 118, 'Freshly grilled food topped with herbs at a culinary festival.'),
    ('culture', 'Caribbean & Multicultural', 'CARIBBEAN &amp;<br>MULTICULTURAL', 'Caribbean events, heritage festivals<br>and multicultural celebrations.', 'palm', 16, 874, 488, 128, 'A Caribbean carnival performer in a colourful feathered headdress.'),
    ('community', 'Community Festivals', 'COMMUNITY<br>FESTIVALS', 'Local, cultural and community events<br>that bring people together.', 'users', 521, 874, 488, 128, 'A father carrying his smiling daughter on his shoulders at a community festival.'),
]


def category_cards():
    return '<div class="festival-category-grid">' + ''.join(
        f'''<a class="festival-category-card festival-category-{key}" id="{key}" href="contact.html?interest={key}#quote" aria-label="Discuss {name}">
          {photo('categories', x, y, w, h, alt, 'festival-category-photo')}
          <div class="festival-category-copy"><span class="festival-category-badge">{icon(symbol)}</span><div><h3>{title}</h3><p>{copy}</p></div>{icon('arrow-right')}</div>
        </a>'''
        for key, name, title, copy, symbol, x, y, w, h, alt in CATEGORIES
    ) + '</div>'


OTHER_CATEGORIES = [
    ('theatre', 'Arts &amp;<br>Culture', 'arts-culture'),
    ('activity', 'Sports &amp;<br>Active Living', 'sports'),
    ('leaf', 'Health &amp;<br>Wellness', 'wellness'),
    ('users', 'Family<br>&amp; Lifestyle', 'family'),
]


CATEGORIES_PAGE = f'''
<div class="reference-page categories-reference">
  {hero('categories', 'Festival<br><em>Categories</em>', 'A diverse mix of events that connect<br>your brand with millions across Ontario.', y=55, h=342, cls='categories-hero')}
  <div class="festival-content">
    {strip(CATEGORY_FEATURES, 'festival-categories-features')}
    <section class="festival-categories-section">
      <div class="ref-wrap festival-categories-intro">
        {heading('EXPLORE OUR FESTIVAL CATEGORIES')}
        <p>From music and food to cultural celebrations and community events,<br class="festival-desktop-break"> ImpactAir puts your brand in the center of the action.</p>
      </div>
      {category_cards()}
    </section>
    <section class="festival-other-types" aria-labelledby="other-types-heading">
      <h2 class="ref-title" id="other-types-heading">OTHER<br>POPULAR<br>FESTIVAL TYPES</h2>
      <div>{''.join(f'<a href="contact.html?interest={key}#quote">{icon(symbol)}<span>{label}</span></a>' for symbol,label,key in OTHER_CATEGORIES)}</div>
    </section>
    <section class="festival-multi-campaign">
      {photo('categories', 10, 1276, 1004, 246, 'An IMPACTAIR billboard on a green festival lawn, ready for a summer brand campaign.', 'festival-multi-photo')}
      <div class="festival-multi-copy">
        {heading('ADVERTISE ACROSS<br>MULTIPLE FESTIVALS')}
        <p>Build brand awareness, drive engagement<br>and reach new customers all summer long.</p>
        {button('Request a 2027 Media Proposal', 'contact.html?interest=2027#quote')}
      </div>
    </section>
  </div>
</div>
'''


FESTIVAL_REFERENCE = {
    'festivals.html': page('2027 Festival Opportunities', 'Put your brand in front of millions at Ontario’s top festivals and events. Explore featured 2027 festival advertising opportunities.', OPPORTUNITIES_PAGE, 'assets/festival-reference.css'),
    '2027-festival-opportunities.html': page('2027 Festival Opportunities', 'Put your brand in front of millions at Ontario’s top festivals and events. Explore featured 2027 festival advertising opportunities.', OPPORTUNITIES_PAGE, 'assets/festival-reference.css'),
    'why-festivals.html': page('Why Festivals?', 'See how high-visibility festival advertising connects your brand with engaged audiences across Ontario.', WHY_FESTIVALS),
    'festival-categories.html': page('Festival Categories', 'Explore music, food, Caribbean, multicultural and community festival advertising with IMPACTAIR across Ontario.', CATEGORIES_PAGE),
}

FESTIVAL_REFERENCE['2027-festival-opportunities.html']['canonical'] = 'festivals.html'
