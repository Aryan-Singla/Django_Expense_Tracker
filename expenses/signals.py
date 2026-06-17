from django.utils import timezone
from django.conf import settings
from django.db.models import Sum
from django.db.models.signals import post_save
from django.core.mail import send_mail, message
from django.dispatch import receiver
from expenses.models import Expense



#  Implementation of Signals here

# @receiver kaam ye hai ki ye signal ko receive karega
# post_save yani save hone ke baad me
# sender vo model jo signal send karega
@receiver(post_save, sender=Expense)

# Function run kiye ki budget exceed nahi ho jaye

# sender vo model jisne expense send kiya hai
# instance -> Vo specific expense object jo save hua hai
# created -> Ek boolean jo batata hai ki create hua hai nahi

def check_budget_not_exceed(sender, instance, created, **kwargs):

    # Basic condition ki create ho gaya hai toh us expense pe jao
    if created:

        # Aur jisne vo expense create kiya hai uss user ko lekar aao
        user = instance.user

        # Aaj ki data nikalo yani (timezone.now() -> will give 2026-06-13 and 10:56:00 but humne yana .date() lagaya hai toh sirf date milgei yani 2026-06-13)
        today = timezone.now().date()

        # Iski help se today vali date se ussi mahine ke phele din pe jao yani 2026-06-01
        start_of_month = today.replace(day=1)


        # Total Spend

        # Ab ek dictonary banao jisme me user yani us user ke liye check karna hai ki expense_date__gte yani gte = greater than equal to start_of_month se badi honi chahiye
        # expense_date__lte yani less than or equal to today se honi chahiye
        total_spend_dict = Expense.objects.filter(
            user=user,
            expense_date__gte=start_of_month,
            expense_date__lte=today,

        #  Ab un dono dates ke beech me jinte bhi expense hai unka total nikal to us user ke liye
        ).aggregate(total=Sum('expense_amount'))


        #  Ab us total ko total_speend me store kar lo
        total_spend = total_spend_dict['total'] or 0

        # Agar user ke montly budget exist karta hai db me to totalSpend valicondition check karo
        if user.monthly_budget and total_spend >= user.monthly_budget:
            subject = "⚠️ Budget Exceeded Alert!"
            message = (
                f"Hello {user.first_name or user.username},\n\n "
                f"Aapka is month ka monthly budget {user.monthly_budget} {user.currency} hai.\n"
                f"Lekin abhi add kiye gaye expense '{instance.expense_title}' ke baad "
                f"aapka total spent {total_spend} {user.currency} ho gaya hai, jo ki budget se zyada hai!\n\n"
                f"Kripya apne expenses ko manage karein."
            )

            email_from = settings.EMAIL_HOST_USER
            send_mail(subject, message, email_from, [user.email])
