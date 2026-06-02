from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()
# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    slug = models.SlugField(
        max_length=120,
        unique=True
    )

    image = models.URLField(blank=True)

    icon = models.CharField(
        max_length=20,
        blank=True
    )

    color = models.CharField(
        max_length=20,
        blank=True
    )

    text_color = models.CharField(
        max_length=20,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products"
    )
    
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

    min_stock = models.PositiveIntegerField(
        default=10
    )

    unit = models.CharField(
        max_length=20,
        default="hộp"
    )

    STATUS_CHOICES = [
        ("active", "Đang bán"),
        ("inactive", "Ngừng bán"),
        ("out_of_stock", "Hết hàng"),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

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

class Review(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    name = models.CharField(max_length=100)

    rating = models.IntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name