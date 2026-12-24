from django.shortcuts import render


def home(request):
    """Public website home page."""
    return render(request, "content/home.html")


def services(request):
    """Public services and pricing page."""
    return render(request, "content/services.html")


def about(request):
    """Public about page."""
    return render(request, "content/about.html")
