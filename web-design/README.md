# Web Design & Development

Responsive, Persian RTL websites with distinct visual identities and real interactive logic — built alongside my AI/computer-vision work. Each website below lives in its **own standalone GitHub repository** with two versions: a self-contained HTML/CSS/JavaScript live site (no external images; visuals are CSS/SVG) and a full Django backend. All are fully responsive Persian RTL, with SEO meta, accessibility basics (ARIA, keyboard support, `prefers-reduced-motion`), tested client-side logic and Django tests in CI.

## Live demo websites

| Website | Design | Key features | Live | Repository |
|---|---|---|---|---|
| **آوا مارکت — E-commerce store** | Warm cream/terracotta editorial | 15 products with SVG illustrations, live search/filter/sort, quick-view modal, cart drawer with quantities, `DEMO10` discount code, free-shipping threshold, separate wishlist & special-offers pages, checkout validation + order confirmation | [Open shop](https://amirmzvj.github.io/ava-market-ecommerce/) | [ava-market-ecommerce](https://github.com/amirmzvj/ava-market-ecommerce) |
| **زرّین — Fine-dining restaurant** | Dark charcoal/gold, candlelit | 29-item tabbed menu, chef specials, CSS-art gallery, chefs, auto testimonials slider, reservation form with full validation + confirmation code, hours/location, FAQ | [Open restaurant](https://amirmzvj.github.io/zarrin-restaurant/) | [zarrin-restaurant](https://github.com/amirmzvj/zarrin-restaurant) |
| **آشیان‌یار — Real-estate platform** | Modern blue/white proptech | 12 listings across 4 cities, search + city/type/price/rooms filters, details modal with tour-request validation, favorites, separate submit-listing & mortgage-calculator pages, agents, animated stats | [Open real estate](https://amirmzvj.github.io/ashianyar-real-estate/) | [ashianyar-real-estate](https://github.com/amirmzvj/ashianyar-real-estate) |

All three brands are fictional portfolio demo projects (noted in each repo's README). Each repo contains the live static site at its root (`index.html`) and the Django backend under `django/`.

## Django versions (HTML/CSS/JavaScript + Django)

Each standalone repo contains a complete, runnable **Django** backend under `django/` (models Product/Order, MenuItem/Reservation, Listing/Agent; migrations, admin, session cart/wishlist/favorites, validated forms, a mortgage-calculator JSON API, an idempotent `seed_demo` command, and tests — 12 + 4 + 10 = 26 across the three repos, run in CI). The static Pages versions above are the public live sites; the Django versions run locally (or deploy to any Django host):

```bash
git clone https://github.com/amirmzvj/ava-market-ecommerce.git
cd ava-market-ecommerce/django
pip install -r requirements.txt
python manage.py migrate && python manage.py seed_demo
python manage.py runserver
```

A combined three-app Django project is also kept in [`django-sites/`](django-sites/) in this portfolio.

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
