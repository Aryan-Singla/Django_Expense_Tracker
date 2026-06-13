from datetime import timezone

from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.db.models import Sum
from django.db.models.signals import post_save
from django.core.mail import send_mail, message
from django.dispatch import receiver

from expenses.models import Expense


@receiver(post_save, sender=Expense)
def check_budget_not_exceed(sender, instance, created, **kwargs):
    if created:
        user = instance.user

        today = timezone.now().date()
        start_of_month = today.replace(day=1)

        total_spend_dict = Expense.objects.filter(

            user=user,
            expense__date__gte=start_of_month,
            expense__date__lt=start_of_month,
        ).aggregate(total=Sum('expense__amount'))

        total_spend = total_spend_dict['total'] or 0

        if user.monthly_budget and total_spend >= user.monthly_budget:
            subject = "⚠️ Budget Exceeded Alert!"
            message = (
                f"Hello {user.first_name or user.username},\n\n "
                f"Aapka is month ka monthly budget {user.monthly_budget} {user.currency} hai.\n"
                f"Lekin abhi add kiye gaye expense '{instance.expense_title}' ke baad "
                f"aapka total spent {total_spend} {user.currency} ho gaya hai, jo ki budget se zyada hai!\n\n"
                f"Kripya apne expenses ko manage karein."
            )

            email_from = settings.Email_HOST_USER
            send_mail(subject, message, email_from, [user.email], fail_silently=True)
