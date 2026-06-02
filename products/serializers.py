from rest_framework import serializers
from .models import Category, Product, Review

from rest_framework import serializers
from .models import Category, Product, Review

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = [
            "id",
            "name",
            "rating",
            "comment",
            "created_at"
        ]
class CategorySerializer(serializers.ModelSerializer):
    count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = "__all__"

    def get_count(self, obj):
        return obj.products.count()

class ProductSerializer(serializers.ModelSerializer):
    _id = serializers.IntegerField(source="id", read_only=True)
    category = serializers.CharField(
        source="category.name",
        read_only=True
    )
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True,
    )

    oldPrice = serializers.DecimalField(
        source="old_price",
        max_digits=10,
        decimal_places=0,
        required=False,
        allow_null=True
    )

    reviewCount = serializers.IntegerField(
        source="review_count",
        required=False
    )
    reviews = ReviewSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Product
        fields = [
            "_id",
            "id",
            "name",
            "status",
            "price",
            "oldPrice",
            "old_price",
            "discount",
            "rating",
            "reviewCount",
            "review_count",
            "sold",
            "stock",
            "category",
            "category_id",
            "brand",
            "sku",
            "description",
            "image",
            "emoji",
            "benefits",
            "specs",
            "tags",
        ]


class CategorySerializer(serializers.ModelSerializer):
    count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = "__all__"

    def get_count(self, obj):
        return obj.products.count()

class ProductSerializer(serializers.ModelSerializer):
    _id = serializers.IntegerField(source="id", read_only=True)
    category = serializers.CharField(
        source="category.name",
        read_only=True
    )
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True,
    )

    oldPrice = serializers.DecimalField(
        source="old_price",
        max_digits=10,
        decimal_places=0,
        required=False,
        allow_null=True
    )

    

    reviewCount = serializers.IntegerField(
        source="review_count",
        required=False
    )

    reviews = ReviewSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Product
        fields = [
            "_id",
            "id",
            "name",
            "status",
            "price",
            "oldPrice",
            "old_price",
            "discount",
            "rating",
            "reviewCount",
            "review_count",
            "reviews",
            "sold",
            "stock",
            "category",
            "category_id",
            "brand",
            "sku",
            "description",
            "image",
            "emoji",
            "benefits",
            "specs",
            "tags",
        ]

