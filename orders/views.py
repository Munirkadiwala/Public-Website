from django.shortcuts import render


def order_list(request):
    """Placeholder order list page for the user panel."""
    return render(request, "orders/order_list.html")
