# Yaha humne vohi serializers ko import kiya hai
from datetime import timezone

from rest_framework import serializers

# Or Yaha accounts ke models se user ko import kiya hai
from accounts.models import User
from django.utils import timezone


# Yaha humne Serializer banaya hai accounts ke liye
# Serializer ka kaam ye hota hai ki Python Object ko JSON me or JSON ko pythonObjects me change karna
class SignupSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(required=True, allow_blank=False)
    last_name = serializers.CharField(required=True, allow_blank=False)
    email = serializers.EmailField(required=True, allow_blank=False)
    password = serializers.CharField(write_only=True, min_length=8)

    # Or Yaha humne ek meta class define ki hai kyuki iski help se hum ye define kar sakte hai konsa model use karna hai
    # Or Konsi fields ka JSON me input or output karna hai
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'phone_number',
                  'password', 'currency', 'monthly_budget','user_joined_date']
        read_only_fields = ['id', 'username', 'user_joined_date']

    #   Django ke developers ne phele hi fix kiya hua hai ki agr serializers me kahi bhi agar validate ka use karenge toh vo automatic verify or detect kar lenge so
    #   Agar hum kisi or name ke function ka use karte hai toh django use detect nahi kar payega or validation nahi run hoga
    def validate(self, dict):
        # humne username ko read only field me add kar diya hai toh Django use general kuch karne ke liye ignore karta hai toh hum
        # dict use dict me add karke usi value ko change kara rahe hai
        dict['username'] = dict.get('email')
        return dict


    #
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        user.is_active = False
        user.save()
        return user


# Checks for the Login Creds
class LoginRequestSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(required=True, write_only=True)


# Checks for the OTP
class OTPVerifySerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    otp = serializers.CharField(required=True, write_only=True, min_length=6, max_length=6)
