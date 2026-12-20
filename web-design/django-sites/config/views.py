from django.shortcuts import render


def home(request):
    """Landing page linking to the three demo sites."""
    return render(request, "home.html")
