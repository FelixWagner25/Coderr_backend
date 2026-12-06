from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from base_info_app.api.serializers import BaseInfoSerializer


class BaseInfoView(APIView):
    """Provides Coderr base info API."""

    permission_classes = [AllowAny]

    def get(self, request):
        """Serializes Response for HTTP get method."""
        serializer = BaseInfoSerializer(instance={})
        return Response(serializer.data)
