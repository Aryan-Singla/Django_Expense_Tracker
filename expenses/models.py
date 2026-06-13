from django.db import models
from expenses.category_choices import Category
from django.conf import settings

class Expense(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    expense_id = models.AutoField(primary_key=True)
    expense_title = models.CharField(max_length=500, blank=False)
    expense_description = models.TextField(blank=True)
    expense_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=False)
    expense_date = models.DateField(blank=False)
    expense_category = models.CharField(
        max_length=100,
        default=Category.FOOD,
        choices=Category.choices,
        blank=False,
        null=False,
    )
    def __str__(self):
        return self.expense_title