from django.urls import path, include
from rest_framework.routers import DefaultRouter
from accounts.views import AuthViewSet

# pyrefly: ignore [missing-import]
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)   

# DRF (Django REST Framework) ke andar 'rest_framework.routers'
# naam ka ek module hota hai.
#
# DefaultRouter is module ke andar bani hui ek class hai.
# Humne 'router' naam ka object create kiya hai jo
# DefaultRouter class ka instance hai.

router = DefaultRouter()


# Router par ViewSet register karne se DRF automatically URLs generate karta hai.
#
# Yahan 'signup' URL prefix hai, isliye endpoint:
# /signup/
# generate hoga.
#
# basename URL path nahi banata.
# basename route names generate karne ke liye use hota hai.
#
# DRF generally route names ko is format me banata hai:
# <basename>-list
# <basename>-detail
#
# Agar basename='signup' hai to route names:
# signup-list
# signup-detail
# ban sakte hain.
#
# In names ka use URL reversing me hota hai:
#
# reverse('signup-list')
#
# jo corresponding URL return karta hai.
#
# Note:
# Route name aur HTTP method alag cheezein hain.
#
# signup-list ka matlab GET nahi hota.
# signup-detail ka matlab bhi GET nahi hota.
#
# Ye sirf route ke names hote hain.
# Kaunsi HTTP methods allowed hongi, ye ViewSet aur Mixins decide karte hain.
#
# Hamare SignupViewSet me sirf CreateModelMixin hai,
# isliye POST /signup/ request handle hogi.

router.register(r'', AuthViewSet, basename='auth')


# Django ne jo bhi urls generate kiye hai vo sare include karo
urlpatterns = [
    path('', include(router.urls)),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]