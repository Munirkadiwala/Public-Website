"""URL configuration for the brainybeam project."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("content.urls")),            # public website
    path("customers/", include("customers.urls")),  # user panel: accounts
    path("orders/", include("orders.urls")),      # user panel: assignment orders
    path("webadmin/", include("dashboard.urls")),  # web admin dashboard
    path("payments/", include("payments.urls")),
    path("contact/", include("contact.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
