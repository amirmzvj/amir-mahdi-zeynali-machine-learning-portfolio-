from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from . import cart as cart_lib
from .forms import CheckoutForm
from .models import Order, OrderItem, Product

SORTS = {
    "newest": "-created_at",
    "price-asc": "price",
    "price-desc": "-price",
    "rating": "-rating",
    "name": "name",
}


def _ctx(request, **extra):
    return {"cart_count": cart_lib.count(request.session), **extra}


def product_list(request):
    products = Product.objects.all()
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    sort = request.GET.get("sort", "newest")
    if q:
        products = products.filter(Q(name__icontains=q) | Q(description__icontains=q))
    if category in Product.Category.values:
        products = products.filter(category=category)
    products = products.order_by(SORTS.get(sort, "-created_at"))
    return render(request, "shop/list.html", _ctx(
        request,
        products=products,
        categories=Product.Category.choices,
        q=q,
        category=category,
        sort=sort,
        featured=Product.objects.filter(featured=True)[:4],
    ))


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    related = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:4]
    return render(request, "shop/detail.html", _ctx(request, product=product, related=related))


@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if not product.in_stock:
        messages.error(request, "این محصول ناموجود است.")
        return redirect(product.get_absolute_url())
    try:
        quantity = int(request.POST.get("quantity", 1))
    except ValueError:
        quantity = 1
    cart_lib.add(request.session, product.pk, max(1, quantity))
    messages.success(request, f"«{product.name}» به سبد خرید اضافه شد.")
    return redirect("shop:cart")


@require_POST
def cart_remove(request, product_id):
    cart_lib.remove(request.session, product_id)
    return redirect("shop:cart")


@require_POST
def cart_update(request, product_id):
    try:
        quantity = int(request.POST.get("quantity", 1))
    except ValueError:
        quantity = 1
    cart_lib.set_quantity(request.session, product_id, quantity)
    return redirect("shop:cart")


def cart_view(request):
    if request.method == "POST":  # apply coupon
        code = request.POST.get("coupon", "").strip().upper()
        if code == cart_lib.COUPON_CODE:
            request.session["coupon"] = code
            messages.success(request, "کد تخفیف ۱۰٪ اعمال شد.")
        else:
            request.session.pop("coupon", None)
            messages.error(request, "کد تخفیف معتبر نیست.")
        return redirect("shop:cart")
    return render(request, "shop/cart.html", _ctx(request, cart=cart_lib.summary(request.session)))


def checkout(request):
    summary = cart_lib.summary(request.session)
    if not summary["items"]:
        messages.error(request, "سبد خرید خالی است.")
        return redirect("shop:list")
    form = CheckoutForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            order = Order.objects.create(
                **form.cleaned_data,
                subtotal=summary["subtotal"],
                discount=summary["discount"],
                shipping=summary["shipping"],
                total=summary["total"],
            )
            for item in summary["items"]:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"],
                    name=item["product"].name,
                    price=item["product"].price,
                    quantity=item["quantity"],
                )
                product = item["product"]
                product.stock = max(0, product.stock - item["quantity"])
                product.save(update_fields=["stock"])
        cart_lib.clear(request.session)
        return redirect("shop:success", order_id=order.pk)
    return render(request, "shop/checkout.html", _ctx(request, form=form, cart=summary))


def checkout_success(request, order_id):
    order = get_object_or_404(Order.objects.prefetch_related("items"), pk=order_id)
    return render(request, "shop/success.html", _ctx(request, order=order))
