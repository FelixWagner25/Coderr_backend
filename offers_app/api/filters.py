from django_filters import rest_framework as filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.exceptions import ValidationError
from offers_app.models import Offer


class StrictDjangoFilterBackend(DjangoFilterBackend):
    """Filter backend that rejects any unkown filter parameter in requests."""

    def filter_queryset(self, request, queryset, view):
        """Validates filter parameters before applying queryset filters."""
        filterset = self.get_filterset(request, queryset, view)
        if filterset is not None:
            allowed_params = set(filterset.filters.keys())
            allowed_params.update(
                ['search', 'ordering', 'page', 'page_size', 'format'])
            unknown_params = (
                set(request.query_params.keys()) - allowed_params)
            if unknown_params:
                raise ValidationError({
                    param: 'Unknown query parameter.'
                    for param in sorted(unknown_params)
                })
        return super().filter_queryset(request, queryset, view)


class OfferFilter(filters.FilterSet):
    """Custom filter set for offer view set. Filter offers by creator_id, min_price and max_delivery_time."""

    creator_id = filters.NumberFilter(
        field_name='user__id', lookup_expr='exact')

    min_price = filters.NumberFilter(field_name='min_price', lookup_expr='gte')

    max_delivery_time = filters.NumberFilter(
        field_name='min_delivery_time', lookup_expr='lte')

    class Meta:
        model = Offer
        fields = ['creator_id', 'min_price', 'max_delivery_time']
