from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet

router = DefaultRouter()
router.register(r'expenses', ExpenseViewSet, basename='expenses')

from django.urls import path
from . import views

urlpatterns = [
    path('', include(router.urls)),
    path('', views.get_expenses),
]