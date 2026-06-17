from django.contrib.auth import authenticate
from accounts.serializers import LoginRequestSerializer
from accounts.serializers import OTPVerifySerializer
from rest_framework import mixins, viewsets, permissions, status
from accounts.models import User
from accounts.serializers import SignupSerializer
from accounts.services.services_otp import generate_and_send_otp, verify_otp
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken


# Yaha Create Mixin sirf user create karne ki facility deta hai
# Par ye GenericViewSet hume Router se integrate karne, queryset se interact karne ki facility deta hai
class AuthViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = User.objects.all()
    serializer_class = SignupSerializer
    permission_classes = [permissions.AllowAny]

    # Ab hum user ke liye ek create function likh rahe hai user to serializer hi create karega hum sirf uski help kar rahe hai

    # Yaha detail ka matlab ye hai ki hum request me koi id nahi deni hai jaise hu, usually dete hai (expense/1/)
    # Ye action ka kaam ye hai url ka defined endpoint banana
    @action(detail=False, methods=['post'], url_path='signup')
    def signup(self, request):

        # Yaha par humne serializer ka ek object banaya fir usse kaha ki mere bhai mere reuested data ke get_serializer function ko bhej diya
        serializer = self.get_serializer(data=request.data)

        # Ab serializer data ko validate karega 
        serializer.is_valid(raise_exception=True)

        # Yaha par humne serializer me create function ko call kiya hai or vaha se jo user return hua vo yaha view me user object me aa gaya
        user = serializer.save()

        # Ab hum OTP generate karenge email pe bhjne ke liye
        generate_and_send_otp(user.email, otp_type="signup")

        return Response(
            {"message": "Registration Successful. Please check your email for OTP"},
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=['post'], url_path='verify-otp')
    def verify_otp_endpoint(self, request):

        # Yaha pe humne serializer ka object banaya fir OTP serializer vale function ko call kiya or bola ki ye lo request data or verify karo
        serializer = OTPVerifySerializer(data=request.data)

        # Ab is point pe serializer us request data ko verify karega
        serializer.is_valid(raise_exception=True)

        # Ab Humne yaha email or OTP ko nikal but with validated data hum chahe toh aise bhi nikal sakte the email = request.data['email'] the but fir unusal data ajata
        email = serializer.validated_data['email']
        otp = serializer.validated_data['otp']

        if verify_otp(email, otp, otp_type="signup"):
            try:
                user = User.objects.get(email=email)
                user.is_active = True
                user.save()

                refresh = RefreshToken.for_user(user)
                return Response({
                    "message": "Account Verified.",
                    "access": str(refresh.access_token),
                },
                    status=status.HTTP_200_OK
                )
            except User.DoesNotExist:
                return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)

        if verify_otp(email, otp, otp_type="login"):
            try:
                user = User.objects.get(email=email)
                refresh = RefreshToken.for_user(user)
                return Response({
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                    "message": "Login Successful"
                }, status=status.HTTP_200_OK)

            except:
                return Response({"error": "Invalid OTP."}, status=status.HTTP_404_NOT_FOUND)

        else:
            return Response(
                {"error": "Invalid or expired OTP"},
                status=status.HTTP_400_BAD_REQUEST
            )

    # For Login
    @action(detail=False, methods=['post'], url_path='login')
    def login_endpoint(self, request):

        serializer = LoginRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        # Check user exist in the db
        try:
            user = User.objects.get(email=email)

            if not user.is_active:
                return Response({
                    "error": "Your account is not active. Please verify otp First"
                }, status=status.HTTP_400_BAD_REQUEST)


        except User.DoesNotExist:
            return Response(
                {"error": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # 2 Password check kare
        user = authenticate(username=email, password=password)

        if user is None:
            return Response(
                {"error": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        generate_and_send_otp(user.email, otp_type="login")

        return Response({
            "message": "OTP Sent to your email for Login. Please check your email for OTP."},
            status=status.HTTP_200_OK
        )
        # 3 Token Nikalo
