# IMPACTAIR

Static, responsive website for IMPACTAIR’s Ontario inflatable billboard campaigns.
The updated layouts cover the homepage, campaign and festival pages, agencies, artwork,
contact, campaign quotes, careers, research and legal pages. The About and Festival
Categories layouts and the gallery, rental, specifications and FAQ resources are also available.

The shared navigation links to the public Audience Intelligence™ overview at
`audience-intelligence/`. Keep its assets and licences together. The guest demo uses public festival information and sample prices. The quote page submits to the planner API after consent. The GitHub Pages copy directs visitors to the Cloudflare quote page. The private planner runs
on a separate host. Never copy its server, database or configuration here.
The 360° preview and the industry and regional guides link to the hosted site.

## Build and publish

```sh
python scripts/build_site.py
```

The generator requires only Python's standard library. It writes the reference pages, refreshes the shared header/footer on existing resource routes, versions stylesheet/script URLs, and copies the site into an ignored `dist/` directory for preview, removing stale HTML outputs. Commit the source changes and generated root HTML together.

GitHub Pages serves the repository's `main` branch from `/` (root), with `index.html` as the homepage, at https://nmjp8989.github.io/impactair/. Deployment needs no package installation, application server or additional build step.

## Source map

| Source | Responsibility |
| --- | --- |
| `scripts/build_site.py` | Shared navigation, footer, metadata, asset versioning and generation |
| `scripts/design_common.py` | Reference photo crops, heroes, buttons, statistics and ribbons |
| `scripts/home_benefits_reference.py` | Home and Benefits |
| `scripts/about_reference.py` | Preserved approved About composition and copy |
| `scripts/festival_reference.py` | Why Festivals, 2027 Opportunities and Festival Categories |
| `scripts/support_reference.py` | Contact, Careers, Privacy, Terms and Artwork Specifications |
| `scripts/agency_reference.py` | Advertising Agencies & Media Buyers |
| `scripts/campaign_reference.py` | Advertising Guidelines, Request a Campaign Quote, Research & Insights and Press Release |
| `assets/campaign-reference.css` | Updated campaign layouts and shared masthead and footer |
| `assets/reference-pages.css` | Shared reference styling and consistent header/footer navigation across all routes |
| `assets/*-reference.css` | Page-specific reference layouts and responsive reflow |
| `assets/impactair.css`, `assets/impactair.js` | Base styling, navigation and enquiry behavior for the twelve generated pages |
| `assets/site.css`, `assets/site.js`, `assets/legacy-theme.css` | Retained resource styling and behavior |

`scripts/main_pages.py` and `scripts/support_pages.py` retain the earlier base definitions; the reference modules provide the active page content in the build. Edit the appropriate reference module for the page.

## Artwork and responsive behavior

The updated photography is delivered as WebP crops in `assets/campaign/` at the source
pixel dimensions. Headings, navigation, forms and artwork specification labels remain
native HTML or SVG so they can reflow and stay sharp at browser zoom. The original
reference sheets for existing routes remain in `assets/references/`. See
`assets/ASSETS.md` for provenance and URL conventions.

The approved About body is preserved, including its full-width hero and closing call to action, 1440 px middle-content cap, mobile reflow, local fonts and pixel-identical lossless WebP source. It uses the same shared header as the other routes. The shared bottom navigation is appended after that body at the user's request.

## Enquiries and supplied content

Contact Us prepares an email draft to
`info@impactair.ca`. The visitor reviews and sends the draft in their email app.
Quote requests are saved with a reference and queued for admin and customer notification. Campaign links preselect the relevant topic. Careers and artwork submission use email
links. Request Full Festival List prepares an enquiry for the full schedule.

The **50 Festivals**, **7 Million People** and **June–September 2027** campaign figures, featured event names and policy copy come from the supplied designs. They were not independently verified as part of implementation. No analytics, advertising cookies or external font service are included.

The large billboard is consistently described as **40 ft × 22 ft**, following the Artwork Specifications reference and resolving the Benefits mockup's conflicting 40 ft × 20 ft label. The second format is **20 ft × 20 ft**. Their respective safe areas are **35.43 ft × 15.74 ft** and **17.72 ft × 14.31 ft**; the page presents these dimensions as native text and SVG.

