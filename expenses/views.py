from fileinput import filename

from django.contrib.auth.models import AbstractUser
from django.core.mail import message
from rest_framework import viewsets, permissions
from urllib3 import HTTPResponse

import expenses
from accounts.models import User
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


# View for the Download Report

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from django.utils import timezone
import pandas as pd
from django.http import HttpResponse

import time
import threading


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def download_report(request):
    print(
        f"Started for user: {request.user.email}"
        f"Thread ID: {threading.get_ident()}"
    )

    time.sleep(20)

    print(
        f"Complete for user: {request.user.email}"
        f"Thread ID: {threading.get_ident()}"
    )

    start_date = request.query_params.get('start_date')
    end_date = request.query_params.get('end_date')

    if not start_date or not end_date:
        return Response(
            {"message": "Please provide Start Date and End Date"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        date_obj_1 = datetime.strptime(start_date, '%Y-%m-%d').date()
        date_obj_2 = datetime.strptime(end_date, '%Y-%m-%d').date()
    except ValueError:
        return Response({
            "message": "Please provide the date in valid format",
        },
            status=status.HTTP_400_BAD_REQUEST)

    if date_obj_1 > date_obj_2:
        return Response(
            {
                "message": "Start Date cannot be greater than End Date",
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    today = timezone.now().date()

    if date_obj_1 > today or date_obj_2 > today:
        return Response(
            {
                "message": "End Date cannot be in Future"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    days_difference = (date_obj_2 - date_obj_1).days

    if days_difference > 365:
        return Response({
            "message": "Cannot download report more the 1 year, Please changes the date accordingly"
        },
            status=status.HTTP_400_BAD_REQUEST)

    # if date_obj_1 < request.user.user_joined_date:
    #     return Response({
    #         "message": "Start Date connot be before the user created date"
    #     },
    #         status=status.HTTP_400_BAD_REQUEST)

    # Ye ek queryset hi return karega jo abhi database se interact nah karega
    expenses_queryset = Expense.objects.filter(
        user=request.user,
        expense_date__range=[date_obj_1, date_obj_2]
    )

    if not expenses_queryset.exists():
        return Response({
            "message": "No expense found for the selected date range"
        }
            , status=status.HTTP_404_NOT_FOUND)

    # Ab ye humne loop laga diya expenese vale queryset pe toh ab ye qieryset baga jayega db ke pass
    data_list = []
    for exp in expenses_queryset:
        data_list.append({
            "Date": exp.expense_date.strftime('%Y-%m-%d'),
            "Title": exp.expense_title,
            "Category": exp.expense_category,
            "Amount": exp.expense_amount,
            "Description": exp.expense_description
        })

    # data_list me jo data store hai use Pandas ke Dats Structure yani DataFrame me store kiya ja raha hai
    # So DataFrame Excel jaisa hota hai kyuki jisme rows or coloumns hote hai
    df = pd.DataFrame(data_list)

    # Abhi server side me data_list se data ko DataFrame me dala ja raha hai
    # Ab humne kya kiye browser ko phele hi idea de diya ki sever tumhe jo reponse bhejga vo excel yani .xlsx ki form me hoga
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')

    # Yaha jo file download hogi uska name bana rahe hai
    filename = f"expense_report_{start_date}_to_{end_date}"

    # Yaha ab hume ye kiya ki browser ko bata diya ki file ko downlaod karne ka link user ko reponse me dena hai
    # Yani as a attachment
    response['Content-Disposition'] = f'attachment; filename="{filename}.xlsx"'

    # Ab pandas ko excel file write karne ke liye engine or writer chahiye toh vo yaha use hue hai
    # Or humne yaha response is liye pass kiya hai kyuki hum file ko server pe store karake user ko sirf link denge download karna ka
    # Or yaha Expenses yani sheet khole ke baad neeche jo sheet 1 likha ata hai uski jagah yaha "Expenses likha ayega"
    # index false yan sheet me kisi bhi tarahka index nahi ayega

    with pd.ExcelWriter(response, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Expenses')

    return response
