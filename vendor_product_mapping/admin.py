from django.contrib import admin
from .models import VendorProductMapping

@admin.register(VendorProductMapping)
class VendorProductMappingAdmin(admin.ModelAdmin):
    list_display = ('parent_vendor', 'child_product', 'primary_mapping', 'is_active')
    list_filter = ('primary_mapping', 'is_active')
