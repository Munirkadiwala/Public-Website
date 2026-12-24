from django.shortcuts import render


def dashboard_home(request):
    """Admin dashboard landing page (login/protection comes in later weeks)."""
    return render(request, "dashboard/home.html")
