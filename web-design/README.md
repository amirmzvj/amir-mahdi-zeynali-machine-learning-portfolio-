# Web Design & Development

Responsive, Persian RTL websites with distinct visual identities and real interactive logic — built alongside my AI/computer-vision work. Every demo below is a single self-contained HTML file (HTML/CSS/JavaScript, no external images; visuals are CSS/SVG), fully responsive, with SEO meta, accessibility basics (ARIA, keyboard support, `prefers-reduced-motion`) and tested client-side logic.

## Live demo websites

| Website | Design | Key features | Live |
|---|---|---|---|
| **آوا مارکت — E-commerce store** | Warm cream/terracotta editorial | 15 products with SVG illustrations, live search/filter/sort, quick-view modal, cart drawer with quantities, `DEMO10` discount code, free-shipping threshold, wishlist, checkout validation + order confirmation | [Open shop](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/shop.html) |
| **زرّین — Fine-dining restaurant** | Dark charcoal/gold, candlelit | 29-item tabbed menu, chef specials, CSS-art gallery, chefs, auto testimonials slider, reservation form with full validation + confirmation code, hours/location, FAQ | [Open restaurant](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/restaurant.html) |
| **آشیان‌یار — Real-estate platform** | Modern blue/white proptech | 12 listings across 4 cities, search + city/type/price/rooms filters, details modal with tour-request validation, favorites, live mortgage calculator, agents, animated stats | [Open real estate](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/real-estate.html) |

All three brands are fictional demos, clearly labelled as such on each page. Source: [`docs/shop.html`](../docs/shop.html), [`docs/restaurant.html`](../docs/restaurant.html), [`docs/real-estate.html`](../docs/real-estate.html).

## Django versions (HTML/CSS/JavaScript + Django)

The same three websites also exist as a complete, runnable **Django** project in [`django-sites/`](django-sites/): three apps (`shop`, `restaurant`, `real_estate`) with models (Product/Order, MenuItem/Reservation, Listing/Agent), migrations, admin, session cart, reservation and checkout forms, favorites, a mortgage-calculator JSON API, distinct templates/static CSS/JS per site, an idempotent `seed_demo` command, and 21 Django tests. The static Pages versions above are the public live demos; the Django version runs locally (or deploys to any Django host):

```bash
cd web-design/django-sites
pip install -r requirements.txt
python manage.py migrate && python manage.py seed_demo
python manage.py runserver
```

## Client website

**[Clinical Psychology Website](https://psych-zv.vercel.app/)** — a live production website for a child & adolescent clinical psychologist: Persian RTL, services, articles, screening assessments (SDQ/SNAP-IV/SCAS-P) with printable A4 reports, built with **Next.js, React and TypeScript**, deployed on Vercel. Code: [github.com/amirmzvj/clinical-psychology-website](https://github.com/amirmzvj/clinical-psychology-website).

## Skills demonstrated

- Semantic HTML, modern CSS (grid/flex, custom properties, animations), vanilla JavaScript state management
- **Django** backends: models/migrations/admin, forms & validation, session cart/favorites, JSON API, management commands, tests
- RTL Persian UX, تومان price formatting, Iranian mobile/postal validation, Jalali-friendly dates
- E-commerce flows: catalog, cart, discount/shipping logic, checkout validation
- Forms with inline errors and confirmation states; modals/drawers with focus and Esc handling
- Data-driven rendering, filtering/sorting, calculators (mortgage annuity), localStorage persistence
- Responsive design, SEO/OG meta, accessibility (ARIA roles/labels, skip links, keyboard navigation)
- Next.js / React / TypeScript for production sites (client website above)

## Author

Amir Mahdi Zeynali — [GitHub](https://github.com/amirmzvj) · [LinkedIn](https://www.linkedin.com/in/amir-mahdi-zeynali)
