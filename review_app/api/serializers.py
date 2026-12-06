from rest_framework import serializers
from profile_app.models import User
from review_app.models import Review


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
