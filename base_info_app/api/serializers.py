from django.db.models import Avg
from rest_framework import serializers
from offer_app.models import Offer
from profile_app.models import BusinessUserProfile
from review_app.models import Review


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
