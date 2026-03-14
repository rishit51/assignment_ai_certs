from rest_framework import serializers
from .models import VendorProductMapping

class VendorProductMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorProductMapping
        exclude = ['is_active']
        read_only_fields = ('id', 'created_at', 'updated_at', 'code')
