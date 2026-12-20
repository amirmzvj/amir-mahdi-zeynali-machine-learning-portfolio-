"""Session-based cart helpers for the shop demo.

Cart lives in the session as ``{"cart": {"<product_id>": qty}, "coupon": "DEMO10"}``.
Pricing rules mirror the static demo: DEMO10 = 10% off, free shipping at/above
2,000,000 تومان, otherwise 90,000 تومان.
"""
from .models import Product

COUPON_CODE = "DEMO10"
COUPON_RATE = 0.10
FREE_SHIPPING_THRESHOLD = 2_000_000
SHIPPING_FEE = 90_000
MAX_QTY = 10


def _cart(session):
    return session.setdefault("cart", {})


def add(session, product_id, quantity=1):
    cart = _cart(session)
    key = str(product_id)
    cart[key] = max(1, min(MAX_QTY, cart.get(key, 0) + quantity))
    session.modified = True


def set_quantity(session, product_id, quantity):
    cart = _cart(session)
    key = str(product_id)
    if quantity <= 0:
        cart.pop(key, None)
    else:
        cart[key] = min(MAX_QTY, quantity)
    session.modified = True


def remove(session, product_id):
    cart = _cart(session)
    cart.pop(str(product_id), None)
    session.modified = True


def clear(session):
    session.pop("cart", None)
    session.pop("coupon", None)
    session.modified = True


def count(session):
    return sum(session.get("cart", {}).values())


def summary(session):
    """Return line items plus subtotal/discount/shipping/total (تومان, ints)."""
    cart = session.get("cart", {})
    products = Product.objects.filter(pk__in=cart.keys())
    by_id = {p.pk: p for p in products}
    items = []
    subtotal = 0
    for key, qty in cart.items():
        product = by_id.get(int(key))
        if product is None:
            continue
        line_total = product.price * qty
        subtotal += line_total
        items.append({"product": product, "quantity": qty, "line_total": line_total})
    coupon = session.get("coupon", "")
    discount = round(subtotal * COUPON_RATE) if coupon == COUPON_CODE else 0
    if not items or subtotal - discount >= FREE_SHIPPING_THRESHOLD:
        shipping = 0
    else:
        shipping = SHIPPING_FEE
    return {
        "items": items,
        "subtotal": subtotal,
        "discount": discount,
        "shipping": shipping,
        "total": subtotal - discount + shipping,
        "coupon": coupon,
        "free_shipping_threshold": FREE_SHIPPING_THRESHOLD,
        "count": sum(i["quantity"] for i in items),
    }
