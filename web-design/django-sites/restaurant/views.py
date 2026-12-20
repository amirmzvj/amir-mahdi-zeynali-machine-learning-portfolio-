from django.shortcuts import get_object_or_404, redirect, render

from .forms import ReservationForm
from .models import MenuItem, Reservation


def _menu_by_category():
    items = MenuItem.objects.filter(available=True)
    return [
        {"value": value, "label": label, "items": [i for i in items if i.category == value]}
        for value, label in MenuItem.Category.choices
    ]


def home(request):
    form = ReservationForm()
    return render(request, "restaurant/home.html", {
        "menu": _menu_by_category(),
        "specials": MenuItem.objects.filter(available=True, tag__icontains="سرآشپز")[:3],
        "form": form,
    })


def reserve(request):
    if request.method != "POST":
        return redirect("restaurant:home")
    form = ReservationForm(request.POST)
    if form.is_valid():
        reservation = Reservation.objects.create(**form.cleaned_data)
        return redirect("restaurant:confirmation", code=reservation.code)
    return render(request, "restaurant/home.html", {
        "menu": _menu_by_category(),
        "specials": MenuItem.objects.filter(available=True, tag__icontains="سرآشپز")[:3],
        "form": form,
    })


def confirmation(request, code):
    reservation = get_object_or_404(Reservation, code=code)
    return render(request, "restaurant/confirmation.html", {"reservation": reservation})
