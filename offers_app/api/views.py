from django.db.models import Min
from rest_framework import filters, generics, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from offers_app.api.filters import OfferFilter, StrictDjangoFilterBackend
from offers_app.api.paginations import OfferListResultPagination
from offers_app.api.permissions import IsObjectCreator
from offers_app.api.serializers import OfferCreateUpdateSerializer, OfferDetailSerializer, OfferListSerializer, OfferRetrieveSerializer
from offers_app.models import Offer, OfferDetail
from profile_app.api.permissions import IsUserTypeBusinessUser


class OfferViewSet(viewsets.ModelViewSet):
    """Provides offer list, create, update, destroy and retrieve APIs."""

    queryset = Offer.objects.annotate(
        min_price=Min('offerdetails__price'),
        min_delivery_time=Min('offerdetails__delivery_time_in_days')
    )
    lookup_url_kwarg = 'id'
    pagination_class = OfferListResultPagination
    filter_backends = [StrictDjangoFilterBackend,
                       filters.OrderingFilter, filters.SearchFilter]
    filterset_class = OfferFilter
    search_fields = ['title', 'description']
    ordering_fields = ['updated_at', 'min_price']
    ordering = ['-updated_at']

    def get_serializer_class(self):
        """Returns the required serializer class depending on the HTTP method."""
        if self.action == 'list':
            return OfferListSerializer
        elif self.action == 'retrieve':
            return OfferRetrieveSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return OfferCreateUpdateSerializer
        else:
            return None

    def get_permissions(self):
        """Returns the required set of permission classes depending on the HTTP method."""
        if self.action == 'list':
            permission_classes = [AllowAny]
        elif self.action == 'retrieve':
            permission_classes = [IsAuthenticated]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated, IsUserTypeBusinessUser]
        elif self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsObjectCreator]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        """Saves instance to database and saves current user to user attribute."""
        serializer.save(user=self.request.user)


class OfferDetailView(generics.RetrieveAPIView):
    """Provides offer detail retrieve API."""

    lookup_url_kwarg = 'id'
    queryset = OfferDetail.objects.all()
    serializer_class = OfferDetailSerializer
    permission_classes = [IsAuthenticated]
