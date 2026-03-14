from rest_framework import serializers
from .models import Vendor

class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        exclude = ['is_active']
        read_only_fields = ('id', 'created_at', 'updated_at', 'code')
