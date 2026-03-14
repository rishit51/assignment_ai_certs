from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        exclude = ['is_active']
        read_only_fields = ('id', 'created_at', 'updated_at', 'code')
