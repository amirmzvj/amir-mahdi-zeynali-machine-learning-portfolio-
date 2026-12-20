from django.urls import path

from . import views

app_name = "real_estate"

urlpatterns = [
    path("", views.listing_list, name="list"),
    path("listing/<int:pk>/", views.listing_detail, name="detail"),
    path("listing/<int:pk>/favorite/", views.toggle_favorite, name="toggle_favorite"),
    path("favorites/", views.favorites, name="favorites"),
    path("calculator/", views.calculator, name="calculator"),
    path("api/mortgage/", views.mortgage_api, name="mortgage_api"),
]
