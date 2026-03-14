from django.contrib import admin
from .models import CourseCertificationMapping

@admin.register(CourseCertificationMapping)
class CourseCertificationMappingAdmin(admin.ModelAdmin):
    list_display = ('parent_course', 'child_certification', 'primary_mapping', 'is_active')
    list_filter = ('primary_mapping', 'is_active')
