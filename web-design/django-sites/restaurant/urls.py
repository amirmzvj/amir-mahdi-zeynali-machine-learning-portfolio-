from django.urls import path

from . import views

app_name = "restaurant"

urlpatterns = [
    path("", views.home, name="home"),
    path("reserve/", views.reserve, name="reserve"),
    path("reservation/<str:code>/", views.confirmation, name="confirmation"),
]
