from django.db import models
from course.models import Course
from certification.models import Certification
from django.db.models import Q
from core.models import TimestampedModel

class CourseCertificationMapping(TimestampedModel):
    parent_course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='certification_mappings')
    child_certification = models.ForeignKey(Certification, on_delete=models.CASCADE, related_name='course_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.parent_course.name} -> {self.child_certification.name}"
    
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['parent_course', 'child_certification'],condition=Q(is_active=True), name='unique_course_certification_mapping'),
            models.UniqueConstraint(
                fields=["parent_course"],
                condition=Q(primary_mapping=True),
                name="unique_primary_per_parent"
            )
        ]
