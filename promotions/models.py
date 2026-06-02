from django.db import models

class Promotion(models.Model):
    TYPE_CHOICES = [
        ("percent", "Percent"),
        ("fixed", "Fixed"),
        ("buy_x_get_y", "Buy X Get Y"),
        ("free_ship", "Free Ship"),
    ]

    name = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField()
    discount = models.IntegerField(default=0)
    min_order = models.IntegerField(default=0)
    active = models.BooleanField(default=True)

    applied_products = models.JSONField(default=list)

    def __str__(self):
        return self.name