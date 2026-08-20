from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Category, Expense
from django.urls import reverse

class ExpenseTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='test', password='1234')
        self.client.login(username='test', password='1234')

        self.category = Category.objects.create(name="Food", user=self.user)

    def test_create_expense(self):
        url = reverse('expenses-list')
        data = {
            "user": self.user.id,
            "category": self.category.id,
            "amount": 500,
            "description": "Lunch",
            "date": "2026-06-01"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 201)

    def test_monthly_summary(self):
        url = reverse('expenses-monthly-summary') + "?month=2026-06"
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_unauthenticated_user_cannot_create_expense(self):
        self.client.logout()

        url = reverse('expenses-list')
        data = {
            "category": self.category.id,
            "amount": 500,
            "description": "Lunch",
            "date": "2026-06-01"
        }

        response = self.client.post(url, data)

        self.assertEqual(response.status_code, 403)

    def test_cannot_use_another_users_category(self):
        other_user = User.objects.create_user(
            username='other',
            password='1234'
        )

        other_category = Category.objects.create(
            name="Entertainment",
            user=other_user
        )

        url = reverse('expenses-list')
        data = {
            "category": other_category.id,
            "amount": 1000,
            "description": "Movie",
            "date": "2026-06-01"
        }

        response = self.client.post(url, data)

        self.assertEqual(response.status_code, 400)

    def test_monthly_summary_requires_month(self):
        url = reverse('expenses-monthly-summary')

        response = self.client.get(url)

        self.assertEqual(response.status_code, 400)

    def test_monthly_summary_invalid_month(self):
        url = reverse('expenses-monthly-summary') + "?month=invalid"

        response = self.client.get(url)

        self.assertEqual(response.status_code, 400)
