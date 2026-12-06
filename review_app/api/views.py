from rest_framework import filters, mixins, viewsets
from rest_framework.permissions import IsAuthenticated
from profile_app.api.permissions import IsUserTypeCustomer
from review_app.api.permissions import IsReviewer
from review_app.api.serializers import ReviewListCreateSerializer, ReviewUpdateSerializer
from review_app.models import Review


class ReviewViewSet(viewsets.GenericViewSet, mixins.ListModelMixin, mixins.CreateModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin):
    """Provides review list, create, update and destroy APIs."""

    lookup_url_kwarg = 'id'
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['updated_at', 'rating']
    ordering = ['updated_at']

    def get_queryset(self):
        """Returns filtered queryset. Filters for business user and reviewer are possible. If no filter is set a queryset with all reviews is returned."""
        queryset = Review.objects.all()

        business_user_param = self.request.query_params.get(
            'business_user_id', None)
        if business_user_param is not None:
            queryset = queryset.filter(business_user=business_user_param)

        reviewer_param = self.request.query_params.get('reviewer_id', None)
        if reviewer_param is not None:
            queryset = queryset.filter(reviewer=reviewer_param)

        return queryset

    def get_serializer_class(self):
        """Returns the required serializer class depending on the HTTP method."""
        if self.action in ['list', 'create']:
            return ReviewListCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return ReviewUpdateSerializer
        else:
            return None

    def get_permissions(self):
        """Returns the required set of permission classes depending on the HTTP method."""
        if self.action == 'list':
            permission_classes = [IsAuthenticated]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated, IsUserTypeCustomer]
        elif self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsReviewer]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        """Saves review instance to database and sets current user to reviewer attribute."""
        serializer.save(reviewer=self.request.user)
