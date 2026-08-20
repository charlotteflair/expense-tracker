from rest_framework import serializers
from .models import Expense, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = '__all__'

    def validate(self, data):
        user = self.context['request'].user
        category = data['category']

        # ✅ Validation: category ownership
        if category.user != user:
            raise serializers.ValidationError("Category does not belong to user")

        return data