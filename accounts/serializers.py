from rest_framework import serializers

from accounts.models import User


class SignupSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(required=True, allow_blank=False)
    last_name = serializers.CharField(required=True, allow_blank=False)
    email = serializers.EmailField(required=True, allow_blank=False)
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'phone_number',
                  'password', 'currency', 'monthly_budget']
        read_only_fields = ['id', 'username']

    #   Django ke developers ne phele hi fix kiya hua hai ki agr serializers me kahi bhi agar validate ka use karenge toh vo automatic verify or detect kar lenge so
    #   Agar hum kisi or name ke function ka use karte hai toh django use detect nahi kar payega or validation nahi run hoga
    def validate(self, dict):
        # humne username ko read only field me add kar diya hai toh Django use general kuch karne ke liye ignore karta hai toh hum
        # dict use dict me add karke usi value ko change kara rahe hai

        dict['username'] = dict.get('email')
        return dict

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
