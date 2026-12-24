from django.shortcuts import render


def payment_list(request):
    """Placeholder payments page."""
    return render(request, "payments/payment_list.html")
