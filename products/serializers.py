from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    _id = serializers.IntegerField(source="id", read_only=True)

    oldPrice = serializers.DecimalField(
        source="old_price",
        max_digits=10,
        decimal_places=0,
        read_only=True
    )

    reviewCount = serializers.IntegerField(
        source="review_count",
        read_only=True
    )

    class Meta:
        model = Product
        fields = [
            "_id",
            "name",
            "price",
            "oldPrice",
            "discount",
            "rating",
            "reviewCount",
            "sold",
            "stock",
            "category",
            "brand",
            "sku",
            "description",
            "image",
            "emoji",
            "benefits",
            "specs",
            "tags",
        ]