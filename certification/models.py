from django.db import models
from core.models import TimestampedModel
from django.db.models import Q
class Certification(TimestampedModel):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['code'], condition = Q(is_active = True), name='unique_certification_code'),
        ]
    
