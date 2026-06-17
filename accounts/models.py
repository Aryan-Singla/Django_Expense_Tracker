# Yaha humne models class ko import kiya jo humari help karega models yani db ke rules ko run karne me
from django.db import models

# Yaha humne django ki auth models ko use kar rahe hai, or import kar rahe hai AbstractUser
# Or AbstractUser jo hota hai vo hume basic functionalities provide karte hai jaise
# first_name, last_name, email, username, etc
from django.contrib.auth.models import AbstractUser

# Or yaha humne enums use kiya hai taaki hume choices mil jaye or uske liye humne ek currency name ka hi folder banaya hai
from accounts.currency_choices import Currency


# Toh yaha humne User model ko import kiya hai or usko extend kiya hai AbstractUser se
class User(AbstractUser):
    # AbstractUser class me User class vala sare fields toh mil jate hai or iska ye fayada hai ki hum isme apne kuch extra fields bhi add kar sakte hai

    # Or ye hai vo extra fields jo humne abhi add ki hai
    phone_number = models.CharField(unique=True, null=False, blank=False, max_length=15)
    monthly_budget = models.DecimalField(decimal_places=2, max_digits=10, null=True, blank=False)
    currency = models.CharField(
        blank=False,
        null=False,
        max_length=10,
        choices=Currency.choices,
    )
    user_joined_date = models.DateField(auto_now_add=True)

    # Jab bhi is object ko print() ya str() se call karein,
    # toh object ki jagah sirf 'username' ki value return hoti hai
    def __str__(self):
        return self.username
