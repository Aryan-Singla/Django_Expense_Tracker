from django.db import models

class Category(models.TextChoices):
    FOOD = 'FOOD', 'Food'
    BILLS = 'BILLS', 'Bills'
    SHOPPING = 'SHOPPING', 'Shopping'
    TRANSPORT = 'TRANSPORT', 'Transport'
    ENTERTAINMENT = 'ENTERTAINMENT', 'Entertainment'
    HEALTH = 'HEALTH', 'Health'
    EDUCATION = 'EDUCATION', 'Education'
    RENT = 'RENT', 'Rent'
    UTILITIES = 'UTILITIES', 'Utilities'
    GROCERIES = 'GROCERIES', 'Groceries'
    TRAVEL = 'TRAVEL', 'Travel'
    SUBSCRIPTIONS = 'SUBSCRIPTIONS', 'Subscriptions'
    OTHER = 'OTHER', 'Other'


# FOOD = 'FOOD', 'Food'

# FOOD : Iska matlab ye hai ki ye is format me code me use hoga
# FOOD : = ke baad ye vala FOOD DB me is format me store hoga
# Food : Is vale Food ka use UI me hoga jaise ki hum django ka admin panel me ya fir django forms me


