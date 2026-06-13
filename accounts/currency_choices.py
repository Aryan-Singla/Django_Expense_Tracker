from django.db import models

class Currency(models.TextChoices):

    INR = 'INR', 'Indian Rupee'
    USD = 'USD', 'US Dollar'
    EUR = 'EUR', 'Euro'
    GBP = 'GBP', 'British Pound'
    JPY = 'JPY', 'Japanese Yen'
    AUD = 'AUD', 'Australian Dollar'
    CAD = 'CAD', 'Canadian Dollar'
    CHF = 'CHF', 'Swiss Franc'
    CNY = 'CNY', 'Chinese Yuan'
    NZD = 'NZD', 'New Zealand Dollar'
    AED = 'AED', 'UAE Dirham'
    SAR = 'SAR', 'Saudi Riyal'
    SGD = 'SGD', 'Singapore Dollar'
    HKD = 'HKD', 'Hong Kong Dollar'