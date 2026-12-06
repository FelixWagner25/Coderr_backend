from django.db.models import Avg
from rest_framework import serializers
from coderr_app.models import BusinessUserProfile, CustomerProfile, FileUpload, Offer, OfferDetail, Order, Review, User


class ReviewListCreateSerializer(serializers.ModelSerializer):
    """Serializes review data for the review list and the review create view."""

    class Meta:
        model = Review
        fields = ['id', 'business_user', 'reviewer', 'rating',
                  'description', 'created_at', 'updated_at']
        read_only_fields = ['reviewer', 'created_at', 'updated_at']

    def validate(self, data):
        """Validates request data on review creation. Ensures the reviewed user is a business user and checks whether a review has already submitted by the user before."""

        reviewer = self.context['request'].user
        business_user = data['business_user']

        if business_user.type != User.UserType.BUSINESS:
            raise serializers.ValidationError(
                {'business_user': 'User is no business user.'})

        if Review.objects.filter(reviewer=reviewer, business_user=business_user).exists():
            raise serializers.ValidationError(
                'You already reviewed this business.')

        return data


class ReviewUpdateSerializer(serializers.ModelSerializer):
    """Serializes review data for the review update view."""

    class Meta:
        model = Review
        fields = ['id', 'business_user', 'reviewer', 'rating',
                  'description', 'created_at', 'updated_at']
        read_only_fields = ['business_user',
                            'reviewer', 'created_at', 'updated_at']


class BaseInfoSerializer(serializers.Serializer):
    """Aggregates platform statistics for and serializes them for the base info view."""

    review_count = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()
    business_profile_count = serializers.SerializerMethodField()
    offer_count = serializers.SerializerMethodField()

    def get_review_count(self, obj):
        """Returns the count of all reviews."""
        return Review.objects.all().count()

    def get_average_rating(self, obj):
        """Returns the average rating of all reviews."""
        rating_avg = Review.objects.aggregate(Avg('rating'))['rating__avg']
        if rating_avg is None:
            return 0.0
        return round(rating_avg, 1)

    def get_business_profile_count(self, obj):
        """Returns the count of all business profiles."""
        return BusinessUserProfile.objects.all().count()

    def get_offer_count(self, obj):
        """Returns the count of all offers."""
        return Offer.objects.all().count()
