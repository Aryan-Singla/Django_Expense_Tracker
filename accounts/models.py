from django.db import models
from django.contrib.auth.models import AbstractUser
from accounts.currency_choices import Currency


class User(AbstractUser):
    # AbstractUser class me User class vala sare fields toh mil jate hai or iska ye fayada hai ki hum isme apne kuch extra fields bhi add kar sakte hai
    phone_number = models.CharField(unique=True, null=False, blank=False, max_length=15)
    monthly_budget = models.DecimalField(decimal_places=2, max_digits=10)
    currency = models.CharField(
        blank=False,
        null=False,
        max_length=10,
        choices=Currency.choices,
    )

    def __str__(self):
        return self.username
