from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Cart, CartItem, Order, OrderItem
from .serializers import CartSerializer, CartItemSerializer
from products.models import Product

class OrderViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def create(self, request):

        order = Order.objects.create(
            user=request.user,
            full_name=request.data.get("fullName"),
            phone=request.data.get("phone"),
            address=request.data.get("address"),
            note=request.data.get("note", ""),
            payment_method=request.data.get("paymentMethod", "cod")
        )

        total = 0

        for item in request.data.get("items", []):

            product = Product.objects.get(
                id=item["productId"]
            )

            qty = item["quantity"]

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                price=product.price
            )

            total += product.price * qty

        order.total_amount = total
        order.save()

        return Response({
            "success": True,
            "order_id": order.id
        })
    
    def list(self, request):
        orders = Order.objects.all().order_by("-created_at")

        result = []

        for order in orders:
            result.append({
                "id": order.id,
                "full_name": order.full_name,
                "phone": order.phone,
                "address": order.address,
                "status": order.status,
                "payment_method": order.payment_method,
                "total_amount": order.total_amount,
                "created_at": order.created_at,
                "items_count": order.items.count(),
                "items": [
                    {
                        "id": item.id,
                        "product_id": item.product.id,
                        "product_name": item.product.name,
                        "product_image": str(item.product.image) if item.product.image else None,
                        "quantity": item.quantity,
                        "price": item.price,
                    }
                    for item in order.items.all()
                ],
            })

        return Response(result)

    @action(detail=False, methods=["get"])
    def list_orders(self, request):

        orders = Order.objects.all().order_by("-created_at")

        result = []

        for order in orders:
            result.append({
                "id": order.id,
                "full_name": order.full_name,
                "phone": order.phone,
                "address": order.address,
                "status": order.status,
                "payment_method": order.payment_method,
                "total_amount": order.total_amount,
                "created_at": order.created_at,
                "items_count": order.items.count()
            })

        return Response(result)



class CartViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def _get_or_create_cart(self, user):
        cart, _ = Cart.objects.get_or_create(user=user)
        return cart

    @action(detail=False, methods=["get"], url_path="list")
    def list_cart(self, request):
        """Get user'"'"'s cart with all items"""
        cart = self._get_or_create_cart(request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)

    @action(detail=False, methods=["post"], url_path="add-item")
    def add_item(self, request):
        cart = self._get_or_create_cart(request.user)

        product_id = request.data.get("product_id")
        quantity = int(request.data.get("quantity", 1))
        pack_type = request.data.get("pack_type", "le")
        pack_size = request.data.get("pack_size")
        price = request.data.get("price")
        old_price = request.data.get("old_price")

        product = get_object_or_404(Product, id=product_id)

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            pack_type=pack_type,
            defaults={
                "quantity": quantity,
                "pack_size": pack_size,
                "price_at_purchase": price,
                "old_price_at_purchase": old_price,
            }
        )

        if not created:
            cart_item.quantity += quantity
            cart_item.pack_size = pack_size or cart_item.pack_size
            cart_item.price_at_purchase = price or cart_item.price_at_purchase
            cart_item.old_price_at_purchase = old_price or cart_item.old_price_at_purchase
            cart_item.save()

        serializer = CartItemSerializer(cart_item)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    

    @action(detail=False, methods=["put", "delete"], url_path="items/(?P<item_id>[0-9]+)")
    def cart_item(self, request, item_id=None):
        cart = self._get_or_create_cart(request.user)

        try:
            cart_item = CartItem.objects.get(id=item_id, cart=cart)
        except CartItem.DoesNotExist:
            return Response(
                {"error": "Cart item not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if request.method == "DELETE":
            cart_item.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

        if request.method == "PUT":
            quantity = request.data.get("quantity", 1)
            cart_item.quantity = max(1, int(quantity))
            cart_item.save()

            serializer = CartItemSerializer(cart_item)
            return Response(serializer.data)

    @action(detail=False, methods=["delete"], url_path="clear")
    def clear_cart(self, request):
        """Clear all items from cart"""
        cart = self._get_or_create_cart(request.user)
        cart.items.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
