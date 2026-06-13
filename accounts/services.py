import random
from django.core.cache import cache
from django.core.mail import send_mail
from django.conf import settings


# Function for the generate and send otp

def generate_and_send_otp(email, otp_type):
    """
    1. 6-digit random OTP generate karta hai.
    2. Redis me 5 minutes ke liye save karta hai.
    3. User ke email par mail send karta hai.
    """

    # Generate OTP
    otp = random.randint(100000, 999999)

    # 2. Redis memory me save Karen (expire in 5 mins / 300 seconds)

    # cache_key ye vo key hai jo hum email or otp se map kar rahe hai
    cache_key = f"otp:{otp_type} : {email}"

    # Ab hum ye cache me set kar denge redis ke liye
    cache.set(cache_key, otp, 300)

    # Simple email send kare
    subject = "Verify Your Account"
    message = f"Your OTP is {otp}. This code is valid for 5 minutes."
    email_from = settings.EMAIL_HOST_USER

    # fail_silently=False -> Iska matlab ye hai ki agar koi email sending me fail ho jata hai toh uska debug karne ke error show kar console me
    send_mail(subject, message, email_from, [email], fail_silently=False)
    return otp


# Verifying the Generated OTP
# User ke Redis cache se OTP verify karna

def verify_otp(email, otp ,otp_type):

    cache_key = f"otp:{otp_type} : {email}"
    saved_otp = cache.get(cache_key)

    if saved_otp and str(saved_otp) == str(otp):
        cache.delete(cache_key)
        return True
    else:
        return False











    













