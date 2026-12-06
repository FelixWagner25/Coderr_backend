from rest_framework import serializers
from offers_app.models import Offer, OfferDetail
from profile_app.models import User


class OfferListUserDetailSerializer(serializers.ModelSerializer):
    """Serializes user data for the user information in the offer list view."""

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username']


class OfferDetailLinkSerializer(serializers.ModelSerializer):
    """Serializes offer detail data for the offer detail information in the offer list view."""

    url = serializers.HyperlinkedIdentityField(
        view_name='offerdetail', lookup_url_kwarg='id')

    class Meta:
        model = OfferDetail
        fields = ['id', 'url']


class OfferRetrieveSerializer(serializers.ModelSerializer):
    """Serializes offer data for the offer retrieve view."""

    details = OfferDetailLinkSerializer(
        many=True, read_only=True, source='offerdetails')
    min_price = serializers.DecimalField(
        read_only=True, max_digits=10, decimal_places=2, coerce_to_string=False)
    min_delivery_time = serializers.IntegerField(read_only=True)

    class Meta:
        model = Offer
        fields = ['id', 'user', 'title', 'image', 'description', 'created_at',
                  'updated_at', 'details', 'min_price', 'min_delivery_time']


class OfferListSerializer(OfferRetrieveSerializer):
    """Serializes offer data for the offer list view."""

    user_details = OfferListUserDetailSerializer(read_only=True, source='user')

    class Meta:
        model = Offer
        fields = ['id', 'user', 'title', 'image', 'description', 'created_at',
                  'updated_at', 'details', 'min_price', 'min_delivery_time', 'user_details']


class OfferDetailSerializer(serializers.ModelSerializer):
    """Serializes offer detail data for the offer detail view."""

    class Meta:
        model = OfferDetail
        fields = ['id', 'title', 'revisions',
                  'delivery_time_in_days', 'price', 'features', 'offer_type']

    def validate(self, data):
        """Validates offer detail request data. Checks if all required fields are sent and throws specific errors if not."""
        required_fields = ['title', 'revisions',
                           'delivery_time_in_days', 'price', 'features', 'offer_type']
        errors = {}
        for field in required_fields:
            if field not in data:
                errors[field] = 'This field is required'

        if errors:
            raise serializers.ValidationError(errors)

        return data


class OfferCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializes offer data for the offer create view and the offer update view."""

    details = OfferDetailSerializer(
        many=True, source='offerdetails', required=False)

    class Meta:
        model = Offer
        fields = ['id', 'title', 'image', 'description', 'details']

    def validate(self, data):
        """Validates offer create request data. Checks whether exactly 3 offer types are provided and checks whether all offer types basic, standard and premium are included."""
        if self.instance is None:
            details = data.get('offerdetails', [])
            if len(details) != 3:
                raise serializers.ValidationError(
                    {'details': 'Exactly 3 offer details are required'})
            required_offer_types = {OfferDetail.OfferType.BASIC,
                                    OfferDetail.OfferType.STANDARD, OfferDetail.OfferType.PREMIUM}
            offer_types = {detail['offer_type'] for detail in details}
            if offer_types != required_offer_types:
                raise serializers.ValidationError(
                    {'details': 'One basic, one standard, one premium offer detail required.'})
        return data

    def update(self, instance, validated_data):
        """Updates related offer instance. Instance replaces previous instance with the same offer type. """
        details = validated_data.pop('offerdetails', [])
        instance = super().update(instance, validated_data)

        for detail in details:
            OfferDetail.objects.update_or_create(
                offer=instance, offer_type=detail['offer_type'], defaults=detail)

        return instance

    def create(self, validated_data):
        """Creates new offer object with offer details."""
        details = validated_data.pop('offerdetails')
        instance = super().create(validated_data)

        for detail in details:
            OfferDetail.objects.create(offer=instance, **detail)

        return instance
