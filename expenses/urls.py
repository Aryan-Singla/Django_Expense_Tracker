from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet, download_report

router = DefaultRouter()
router.register(r'expense', ExpenseViewSet, basename='expense')

urlpatterns = [
    path('', include(router.urls)),
    path('download-report/', download_report, name='download-report')
]

