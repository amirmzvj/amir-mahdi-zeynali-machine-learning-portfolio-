from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Agent, Listing


def _favorites(request):
    return request.session.get("favorites", [])


def listing_list(request):
    listings = Listing.objects.select_related("agent").all()
    q = request.GET.get("q", "").strip()
    city = request.GET.get("city", "")
    type_ = request.GET.get("type", "")
    max_price = request.GET.get("max_price", "")
    min_rooms = request.GET.get("rooms", "")
    if q:
        listings = listings.filter(
            Q(title__icontains=q) | Q(neighborhood__icontains=q) | Q(description__icontains=q)
        )
    if city:
        listings = listings.filter(city=city)
    if type_ in Listing.Type.values:
        listings = listings.filter(type=type_)
    if max_price.isdigit():
        listings = listings.filter(price__lte=int(max_price))
    if min_rooms.isdigit():
        listings = listings.filter(rooms__gte=int(min_rooms))
    return render(request, "real_estate/list.html", {
        "listings": listings,
        "cities": Listing.objects.values_list("city", flat=True).distinct().order_by("city"),
        "types": Listing.Type.choices,
        "agents": Agent.objects.all()[:4],
        "favorites": _favorites(request),
        "filters": {"q": q, "city": city, "type": type_, "max_price": max_price, "rooms": min_rooms},
    })


def listing_detail(request, pk):
    listing = get_object_or_404(Listing.objects.select_related("agent"), pk=pk)
    similar = Listing.objects.filter(city=listing.city).exclude(pk=pk)[:3]
    return render(request, "real_estate/detail.html", {
        "listing": listing,
        "similar": similar,
        "is_favorite": pk in _favorites(request),
        "favorites": _favorites(request),
    })


@require_POST
def toggle_favorite(request, pk):
    get_object_or_404(Listing, pk=pk)
    favorites = _favorites(request)
    if pk in favorites:
        favorites.remove(pk)
    else:
        favorites.append(pk)
    request.session["favorites"] = favorites
    request.session.modified = True
    return redirect(request.POST.get("next") or "real_estate:list")


def favorites(request):
    listings = Listing.objects.filter(pk__in=_favorites(request))
    return render(request, "real_estate/favorites.html", {
        "listings": listings,
        "favorites": _favorites(request),
    })


def mortgage_math(price, down_payment, annual_rate, years):
    """Annuity loan math; returns dict of ints (تومان)."""
    principal = max(0, price - down_payment)
    months = int(years * 12)
    monthly_rate = annual_rate / 100 / 12
    if principal == 0 or months == 0:
        monthly = 0
    elif monthly_rate == 0:
        monthly = principal / months
    else:
        factor = (1 + monthly_rate) ** months
        monthly = principal * monthly_rate * factor / (factor - 1)
    total = monthly * months
    return {
        "principal": round(principal),
        "months": months,
        "monthly_payment": round(monthly),
        "total_payment": round(total),
        "total_interest": round(total - principal),
    }


def _parse_mortgage_params(params):
    price = float(params.get("price", 0))
    down_payment = float(params.get("down_payment", 0))
    if "loan_amount" in params:  # alternative: give the loan directly
        price = float(params["loan_amount"]) + down_payment
    annual_rate = float(params.get("annual_rate", 18))
    years = float(params.get("years", 10))
    if price < 0 or down_payment < 0 or down_payment > price:
        raise ValueError("مبلغ پیش‌پرداخت نمی‌تواند از قیمت بیشتر باشد.")
    if not (0 <= annual_rate <= 100):
        raise ValueError("نرخ سود سالانه باید بین ۰ تا ۱۰۰ درصد باشد.")
    if not (1 <= years <= 30):
        raise ValueError("مدت وام باید بین ۱ تا ۳۰ سال باشد.")
    return price, down_payment, annual_rate, years


def mortgage_api(request):
    """GET /real-estate/api/mortgage/?price=&down_payment=&annual_rate=&years="""
    try:
        price, down_payment, annual_rate, years = _parse_mortgage_params(request.GET)
    except (TypeError, ValueError) as exc:
        return JsonResponse({"error": str(exc) or "پارامترهای نامعتبر"}, status=400)
    result = mortgage_math(price, down_payment, annual_rate, years)
    result.update({"price": round(price), "down_payment": round(down_payment),
                   "annual_rate": annual_rate, "years": years})
    return JsonResponse(result)


def calculator(request):
    defaults = {"price": 5_000_000_000, "down_payment": 2_000_000_000, "annual_rate": 18, "years": 10}
    result = None
    error = None
    values = defaults
    if request.GET:
        try:
            price, down_payment, annual_rate, years = _parse_mortgage_params(request.GET)
            values = {"price": int(price), "down_payment": int(down_payment),
                      "annual_rate": annual_rate, "years": int(years)}
            result = mortgage_math(price, down_payment, annual_rate, years)
        except (TypeError, ValueError) as exc:
            error = str(exc) or "پارامترهای نامعتبر"
    return render(request, "real_estate/calculator.html",
                  {"values": values, "result": result, "error": error})
