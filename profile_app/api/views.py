from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from profile_app.models import BusinessUserProfile, CustomerProfile, User
from profile_app.api.permissions import IsProfileOwner
from .serializers import BusinessProfileSerializer, CustomerProfileSerializer, ProfileDetailSerializer


class BusinessProfileView(generics.ListAPIView):
    """Provides business profile list API."""

    queryset = BusinessUserProfile.objects.all()
    serializer_class = BusinessProfileSerializer
    permission_classes = [IsAuthenticated]


class CustomerProfileView(generics.ListAPIView):
    """Provides customer profile list API."""

    queryset = CustomerProfile.objects.all()
    serializer_class = CustomerProfileSerializer
    permission_classes = [IsAuthenticated]


class ProfileDetailView(generics.RetrieveUpdateAPIView):
    """Provides profile detail retrieve API."""

    queryset = User.objects.all()
    serializer_class = ProfileDetailSerializer

    def get_permissions(self):
        """Returns the required set of permission classes depending on the HTTP method."""
        if self.request.method == 'GET':
            permission_classes = [IsAuthenticated]
        elif self.request.method in ['PUT', 'PATCH']:
            permission_classes = [IsAuthenticated, IsProfileOwner]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
