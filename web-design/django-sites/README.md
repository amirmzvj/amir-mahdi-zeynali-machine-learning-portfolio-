# Django Demo Sites — فروشگاه، رستوران، املاک

Server-side (Django) versions of the three static Persian RTL demo websites in
[`../../docs/`](../../docs/): **آوا مارکت** (e-commerce, cream/terracotta),
**زرّین** (fine-dining restaurant, dark/gold) and **آشیان‌یار** (real-estate
platform, blue/white). All brands, products, prices and people are fictional
demo data. No external images — visuals are CSS/emoji.

## Run it

Requires Python 3.10+.

```bash
cd web-design/django-sites
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo      # idempotent demo data (safe to re-run)
python manage.py runserver
```

Then open:

| URL | What |
|---|---|
| <http://127.0.0.1:8000/> | Landing page linking to the three sites |
| <http://127.0.0.1:8000/shop/> | آوا مارکت — catalog, search/filter/sort, product pages |
| <http://127.0.0.1:8000/shop/cart/> | Session cart (coupon `DEMO10` = 10% off, free shipping ≥ ۲٬۰۰۰٬۰۰۰ تومان) |
| <http://127.0.0.1:8000/shop/checkout/> | Checkout → creates an `Order` + `OrderItem`s, decrements stock |
| <http://127.0.0.1:8000/restaurant/> | زرّین — tabbed menu from the DB + reservation form |
| <http://127.0.0.1:8000/real-estate/> | آشیان‌یار — listings with city/type/price/rooms/search filters |
| <http://127.0.0.1:8000/real-estate/calculator/> | Mortgage calculator (annuity formula) |
| <http://127.0.0.1:8000/real-estate/api/mortgage/?price=5000000000&down_payment=2000000000&annual_rate=18&years=10> | Mortgage JSON API |
| <http://127.0.0.1:8000/admin/> | Django admin (create a user first, see below) |

Admin:

```bash
python manage.py createsuperuser
```

Tests:

```bash
python manage.py test
python manage.py check
```

## What's inside

```
django-sites/
├── config/            # settings, root urls, wsgi/asgi, landing view
├── shop/              # Product, Order, OrderItem · session cart + coupon/shipping · checkout
│   └── management/commands/seed_demo.py   # seeds all three sites
├── restaurant/        # MenuItem, Reservation (validation + confirmation code)
├── real_estate/       # Agent, Listing · filters, session favorites, mortgage view + JSON API
├── templates/         # shared RTL base.html + landing page
└── static/css/        # landing styles (each app keeps its own static/<app>/ css+js)
```

Each app has its own `templates/<app>/base.html` extending the shared base,
its own CSS/JS under `static/<app>/`, admin registration, migrations and
`tests.py` (Django test client: list/filter, cart totals, checkout creating
an order, reservation validation, listing filters, mortgage API math).

Seed data: 15 products, 24 menu items, 4 agents, 12 listings.

> Demo only: `DEBUG = True`, placeholder `SECRET_KEY`, SQLite. Do not deploy as-is.
