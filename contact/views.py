from django.shortcuts import render


def contact_page(request):
    """Public contact page (form submission comes in later weeks)."""
    return render(request, "contact/contact.html")
