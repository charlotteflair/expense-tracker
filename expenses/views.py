from django.http import JsonResponse

def get_expenses(request):
    return JsonResponse({"message": "GET works"})

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum
from datetime import datetime
    
from rest_framework.viewsets import ModelViewSet
from .models import Expense
from .serializers import ExpenseSerializer

class ExpenseViewSet(ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer

    @action(detail=False, methods=['get'], url_path='monthly-summary')
    def monthly_summary(self, request):
        month = request.query_params.get('month')

        if not month:
            return Response(
                {"error": "month is required. Use YYYY-MM format."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            month_date = datetime.strptime(month, '%Y-%m')
        except ValueError:
            return Response(
                {"error": "Invalid month format. Use YYYY-MM."},
                status=status.HTTP_400_BAD_REQUEST
            )

        expenses = Expense.objects.filter(
            user=request.user,
            date__year=month_date.year,
            date__month=month_date.month
        )

        total = expenses.aggregate(total=Sum('amount'))['total'] or 0

        return Response({
            "month": month,
            "total": total,
            "expenses": ExpenseSerializer(expenses, many=True).data
        })