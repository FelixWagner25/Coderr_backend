from django.db.models import Min, Q
from django.shortcuts import get_object_or_404
from rest_framework import filters, generics, mixins, viewsets
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from .filters import OfferFilter, StrictDjangoFilterBackend
from ..models import BusinessUserProfile, CustomerProfile, Offer, OfferDetail, Order, Review, User
from .pagination import OfferListResultPagination
from .permissions import IsObjectCreator, IsOrderBusinessUser, IsProfileOwner, IsReviewer, IsUserTypeCustomer, IsUserTypeBusinessUser
from .serializers import BaseInfoSerializer, BusinessProfileSerializer, CustomerProfileSerializer, OfferCreateUpdateSerializer, OfferDetailSerializer, OfferListSerializer, OfferRetrieveSerializer, OrderCreateSerializer, OrderUpdateSerializer, OrderListSerializer, ProfileDetailSerializer, ReviewListCreateSerializer, ReviewUpdateSerializer


class OrderListCreateView(generics.ListCreateAPIView):
    '''Provides order list and order create APIs'''

    def get_queryset(self):
        '''Returns all orders related to the request's user.'''
        user = self.request.user
        return Order.objects.filter(Q(customer_user=user) | Q(business_user=user)).distinct()

    def perform_create(self, serializer):
        '''Creates a new order using the referenced offer detail.'''
        offer_detail_id = serializer.validated_data['offer_detail_id']
        offer_detail = get_object_or_404(OfferDetail, id=offer_detail_id)
        serializer.save(customer_user=self.request.user, business_user=offer_detail.offer.user, title=offer_detail.title, revisions=offer_detail.revisions,
                        delivery_time_in_days=offer_detail.delivery_time_in_days, price=offer_detail.price, features=offer_detail.features, offer_type=offer_detail.offer_type)

    def get_serializer_class(self):
        '''Returns the required serializer class depending on the HTTP method.'''
        if self.request.method == 'GET':
            return OrderListSerializer
        elif self.request.method == 'POST':
            return OrderCreateSerializer

    def get_permissions(self):
        '''Returns the required set of permission classes depending on the HTTP method.'''
        if self.request.method == 'GET':
            permission_classes = [IsAuthenticated]
        elif self.request.method == 'POST':
            permission_classes = [IsAuthenticated, IsUserTypeCustomer]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]


class OrderDetailView(generics.UpdateAPIView):
    '''Provides order update API.'''

    queryset = Order.objects.all()
    lookup_url_kwarg = 'id'
    serializer_class = OrderUpdateSerializer
    permission_classes = [IsAuthenticated,
                          IsUserTypeBusinessUser, IsOrderBusinessUser]


class OrderCountView(APIView):
    '''Provides order count API.'''

    permission_classes = [IsAuthenticated]

    def get(self, request, business_user_id):
        '''Calculates order count of request user and returns result as response.'''
        user = get_object_or_404(User, id=business_user_id)

        order_count = Order.objects.filter(Q(status=Order.OrderStatus.IN_PROGRESS) & Q(
            business_user=user)).count()
        return Response({'order_count': order_count})


class OrderCompletedCountView(generics.ListAPIView):
    '''Provides order completed count API.'''

    permission_classes = [IsAuthenticated]

    def get(self, request, business_user_id):
        '''Calculates completed order count of request user and returns result as response.'''
        user = get_object_or_404(User, id=business_user_id)

        completed_order_count = Order.objects.filter(Q(status=Order.OrderStatus.COMPLETED) & Q(
            business_user=user)).count()
        return Response({'completed_order_count': completed_order_count})


class ReviewViewSet(viewsets.GenericViewSet, mixins.ListModelMixin, mixins.CreateModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin):
    '''Provides review list, create, update and destroy APIs.'''

    lookup_url_kwarg = 'id'
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['updated_at', 'rating']
    ordering = ['updated_at']

    def get_queryset(self):
        '''Returns filtered queryset. Filters for business user and reviewer are possible. If no filter is set a queryset with all reviews is returned.'''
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
        '''Returns the required serializer class depending on the HTTP method.'''
        if self.action in ['list', 'create']:
            return ReviewListCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return ReviewUpdateSerializer
        else:
            return None

    def get_permissions(self):
        '''Returns the required set of permission classes depending on the HTTP method.'''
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
        '''Saves review instance to database and sets current user to reviewer attribute.'''
        serializer.save(reviewer=self.request.user)


class OfferViewSet(viewsets.ModelViewSet):
    '''Provides offer list, create, update, destroy and retrieve APIs.'''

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
        '''Returns the required serializer class depending on the HTTP method.'''
        if self.action == 'list':
            return OfferListSerializer
        elif self.action == 'retrieve':
            return OfferRetrieveSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return OfferCreateUpdateSerializer
        else:
            return None

    def get_permissions(self):
        '''Returns the required set of permission classes depending on the HTTP method.'''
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
        '''Saves instance to database and saves current user to user attribute.'''
        serializer.save(user=self.request.user)


class OfferDetailView(generics.RetrieveAPIView):
    '''Provides offer detail retrieve API.'''

    lookup_url_kwarg = 'id'
    queryset = OfferDetail.objects.all()
    serializer_class = OfferDetailSerializer
    permission_classes = [IsAuthenticated]


class BusinessProfileView(generics.ListAPIView):
    '''Provides business profile list API.'''

    queryset = BusinessUserProfile.objects.all()
    serializer_class = BusinessProfileSerializer
    permission_classes = [IsAuthenticated]


class CustomerProfileView(generics.ListAPIView):
    '''Provides customer profile list API.'''

    queryset = CustomerProfile.objects.all()
    serializer_class = CustomerProfileSerializer
    permission_classes = [IsAuthenticated]


class ProfileDetailView(generics.RetrieveUpdateAPIView):
    '''Provides profile detail retrieve API.'''

    queryset = User.objects.all()
    serializer_class = ProfileDetailSerializer

    def get_permissions(self):
        '''Returns the required set of permission classes depending on the HTTP method.'''
        if self.request.method == 'GET':
            permission_classes = [IsAuthenticated]
        elif self.request.method in ['PUT', 'PATCH']:
            permission_classes = [IsAuthenticated, IsProfileOwner]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]


class BaseInfoView(APIView):
    '''Provides Coderr base info API.'''

    permission_classes = [AllowAny]

    def get(self, request):
        '''Serializes Response for HTTP get method.'''
        serializer = BaseInfoSerializer(instance={})
        return Response(serializer.data)
