from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("admin/", admin.site.urls),
    path("shop/", include("shop.urls")),
    path("restaurant/", include("restaurant.urls")),
    path("real-estate/", include("real_estate.urls")),
]
