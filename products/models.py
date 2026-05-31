from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    
    brand = models.CharField(max_length=100)

    sku = models.CharField(max_length=100, unique=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=0
    )

    old_price = models.DecimalField(
        max_digits=10,
        decimal_places=0,
        null=True,
        blank=True
    )

    discount = models.PositiveIntegerField(default=0)

    rating = models.FloatField(default=0)

    review_count = models.PositiveIntegerField(default=0)

    sold = models.PositiveIntegerField(default=0)

    stock = models.PositiveIntegerField(default=0)

    description = models.TextField(blank=True)

    image = models.URLField(blank=True)

    emoji = models.CharField(
        max_length=10,
        blank=True
    )

    benefits = models.JSONField(
        default=list,
        blank=True
    )

    specs = models.JSONField(
        default=list,
        blank=True
    )

    tags = models.JSONField(
        default=list,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name