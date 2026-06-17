from django.apps import AppConfig


class ExpensesConfig(AppConfig):
    name = 'expenses'


    # def ready(self):
    #     import expenses.signals # Signal ko import karne ke liye humne ye use kiya
