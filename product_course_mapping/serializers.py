from rest_framework import serializers
from .models import ProductCourseMapping

class ProductCourseMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCourseMapping
        exclude = ['is_active']
        read_only_fields = ('id', 'created_at', 'updated_at', 'code')
