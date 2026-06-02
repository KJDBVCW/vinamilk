from rest_framework import viewsets
from .models import Category, Product, Review
from .serializers import CategorySerializer, ProductSerializer, ReviewSerializer

from rest_framework import viewsets, status

from rest_framework.response import Response
from rest_framework.decorators import action

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category").all().order_by("-id")
    serializer_class = ProductSerializer
    @action(
    detail=True,
        methods=["get", "post"]
    )
    def reviews(self, request, pk=None):

        product = self.get_object()

        if request.method == "GET":

            reviews = product.reviews.all()

            serializer = ReviewSerializer(
                reviews,
                many=True
            )

            return Response(serializer.data)

        serializer = ReviewSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(
                product=product,
                name="Khách hàng"
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

