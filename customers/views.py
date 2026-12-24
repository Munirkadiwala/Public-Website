from django.shortcuts import render


def profile(request):
    """Placeholder customer profile page for the user panel."""
    return render(request, "customers/profile.html")
