from django.db.models import Min, Q
from django.shortcuts import get_object_or_404
from rest_framework import filters, generics, mixins, viewsets
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from ...offer_app.api.filters import OfferFilter, StrictDjangoFilterBackend
from ..models import BusinessUserProfile, CustomerProfile, Offer, OfferDetail, Order, Review, User
from .pagination import OfferListResultPagination
from .permissions import IsObjectCreator, IsOrderBusinessUser, IsProfileOwner, IsReviewer, IsUserTypeCustomer, IsUserTypeBusinessUser
from .serializers import BaseInfoSerializer, BusinessProfileSerializer, CustomerProfileSerializer, OfferCreateUpdateSerializer, OfferDetailSerializer, OfferListSerializer, OfferRetrieveSerializer, OrderCreateSerializer, OrderUpdateSerializer, OrderListSerializer, ProfileDetailSerializer, ReviewListCreateSerializer, ReviewUpdateSerializer


class BaseInfoView(APIView):
    """Provides Coderr base info API."""

    permission_classes = [AllowAny]

    def get(self, request):
        """Serializes Response for HTTP get method."""
        serializer = BaseInfoSerializer(instance={})
        return Response(serializer.data)
