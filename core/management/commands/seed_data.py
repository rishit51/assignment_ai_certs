from django.core.management.base import BaseCommand
from vendor.models import Vendor
from product.models import Product
from course.models import Course
from certification.models import Certification
from vendor_product_mapping.models import VendorProductMapping
from product_course_mapping.models import ProductCourseMapping
from course_ceritification_mapping.models import CourseCertificationMapping

class Command(BaseCommand):
    help = 'Seeds the database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Seed Vendors
        vendor1, _ = Vendor.objects.get_or_create(code='V001', defaults={'name': 'Vendor 1', 'description': 'First vendor'})
        vendor2, _ = Vendor.objects.get_or_create(code='V002', defaults={'name': 'Vendor 2', 'description': 'Second vendor'})

        # Seed Products
        product1, _ = Product.objects.get_or_create(code='P001', defaults={'name': 'Product 1', 'description': 'First product'})
        product2, _ = Product.objects.get_or_create(code='P002', defaults={'name': 'Product 2', 'description': 'Second product'})

        # Seed Courses
        course1, _ = Course.objects.get_or_create(code='C001', defaults={'name': 'Course 1', 'description': 'First course'})
        course2, _ = Course.objects.get_or_create(code='C002', defaults={'name': 'Course 2', 'description': 'Second course'})

        # Seed Certifications
        cert1, _ = Certification.objects.get_or_create(code='CERT001', defaults={'name': 'Certification 1', 'description': 'First certification'})
        cert2, _ = Certification.objects.get_or_create(code='CERT002', defaults={'name': 'Certification 2', 'description': 'Second certification'})

        # Seed Mappings
        VendorProductMapping.objects.get_or_create(parent_vendor=vendor1, child_product=product1, defaults={'primary_mapping': True})
        VendorProductMapping.objects.get_or_create(parent_vendor=vendor2, child_product=product2, defaults={'primary_mapping': True})

        ProductCourseMapping.objects.get_or_create(parent_product=product1, child_course=course1, defaults={'primary_mapping': True})
        ProductCourseMapping.objects.get_or_create(parent_product=product2, child_course=course2, defaults={'primary_mapping': True})

        CourseCertificationMapping.objects.get_or_create(parent_course=course1, child_certification=cert1, defaults={'primary_mapping': True})
        CourseCertificationMapping.objects.get_or_create(parent_course=course2, child_certification=cert2, defaults={'primary_mapping': True})

        self.stdout.write(self.style.SUCCESS('Successfully seeded data.'))
