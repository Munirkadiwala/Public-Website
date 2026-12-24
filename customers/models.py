from django.contrib.auth.models import User
from django.db import models


class Customer(models.Model):
    """Extra profile information for a customer account.

    Authentication (email/username and password) is handled by Django's
    built-in User model; this model stores the additional customer details.
    """

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="customer")
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    contact_number = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name
