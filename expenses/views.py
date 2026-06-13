from rest_framework import viewsets, permissions
from expenses.models import Expense
from expenses.serializers import ExpenseSerializer


class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer

    permission_classes = [permissions.IsAuthenticated]

    # Yaha iska matlab ye hai ki Expense me se objects ko filter karo 
    # or usi user ke liye 
    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


  
  
