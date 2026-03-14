from django.db import models
from django.db.models import Q
from vendor.models import Vendor
from product.models import Product
from core.models import TimestampedModel

class VendorProductMapping(TimestampedModel):
    parent_vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='product_mappings')
    child_product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='vendor_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.parent_vendor.name} -> {self.child_product.name}"

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['parent_vendor', 'child_product'], condition=Q(is_active = True), name='unique_vendor_product_mapping'),
            models.UniqueConstraint(
                fields=["parent_vendor"],
                condition=Q(primary_mapping=True),
                name="unique_primary_per_parent_vendor"
            )
        ]