from rest_framework import serializers
from .models import CourseCertificationMapping

class CourseCertificationMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseCertificationMapping
        exclude = ['is_active']
        read_only_fields = ('id', 'created_at', 'updated_at', 'code')
