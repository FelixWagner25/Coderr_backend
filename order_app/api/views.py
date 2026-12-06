from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from offer_app.models import OfferDetail
from order_app.api.permissions import IsOrderBusinessUser
from order_app.api.serializers import OrderCreateSerializer, OrderUpdateSerializer, OrderListSerializer
from order_app.models import Order
from profile_app.api.permissions import IsUserTypeBusinessUser, IsUserTypeCustomer
from profile_app.models import User


class OrderListCreateView(generics.ListCreateAPIView):
    """Provides order list and order create APIs"""

    def get_queryset(self):
        """Returns all orders related to the request's user."""
        user = self.request.user
        return Order.objects.filter(Q(customer_user=user) | Q(business_user=user)).distinct()

    def perform_create(self, serializer):
        """Creates a new order using the referenced offer detail."""
        offer_detail_id = serializer.validated_data['offer_detail_id']
        offer_detail = get_object_or_404(OfferDetail, id=offer_detail_id)
        serializer.save(customer_user=self.request.user, business_user=offer_detail.offer.user, title=offer_detail.title, revisions=offer_detail.revisions,
                        delivery_time_in_days=offer_detail.delivery_time_in_days, price=offer_detail.price, features=offer_detail.features, offer_type=offer_detail.offer_type)

    def get_serializer_class(self):
        """Returns the required serializer class depending on the HTTP method."""
        if self.request.method == 'GET':
            return OrderListSerializer
        elif self.request.method == 'POST':
            return OrderCreateSerializer

    def get_permissions(self):
        """Returns the required set of permission classes depending on the HTTP method."""
        if self.request.method == 'GET':
            permission_classes = [IsAuthenticated]
        elif self.request.method == 'POST':
            permission_classes = [IsAuthenticated, IsUserTypeCustomer]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]


class OrderDetailView(generics.UpdateAPIView):
    """Provides order update API."""

    queryset = Order.objects.all()
    lookup_url_kwarg = 'id'
    serializer_class = OrderUpdateSerializer
    permission_classes = [IsAuthenticated,
                          IsUserTypeBusinessUser, IsOrderBusinessUser]


class OrderCountView(APIView):
    """Provides order count API."""

    permission_classes = [IsAuthenticated]

    def get(self, request, business_user_id):
        """Calculates order count of request user and returns result as response."""
        user = get_object_or_404(User, id=business_user_id)

        order_count = Order.objects.filter(Q(status=Order.OrderStatus.IN_PROGRESS) & Q(
            business_user=user)).count()
        return Response({'order_count': order_count})


class OrderCompletedCountView(generics.ListAPIView):
    """Provides order completed count API."""

    permission_classes = [IsAuthenticated]

    def get(self, request, business_user_id):
        """Calculates completed order count of request user and returns result as response."""
        user = get_object_or_404(User, id=business_user_id)

        completed_order_count = Order.objects.filter(Q(status=Order.OrderStatus.COMPLETED) & Q(
            business_user=user)).count()
        return Response({'completed_order_count': completed_order_count})
