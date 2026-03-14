from django.db import models
from django.db.models import Q
from product.models import Product
from course.models import Course
from core.models import TimestampedModel

class ProductCourseMapping(TimestampedModel):
    parent_product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='course_mappings')
    child_course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='product_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
   
    def __str__(self):
        return f"{self.parent_product.name} -> {self.child_course.name}"

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['parent_product', 'child_course'],condition= Q(is_active = True), name='unique_product_course_mapping'),
            models.UniqueConstraint(
                fields=["parent_product"],
                condition=Q(primary_mapping=True),
                name="unique_primary_per_parent_product"
            )
        ]

