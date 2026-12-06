from rest_framework import serializers
from profile_app.models import BusinessUserProfile, CustomerProfile, User


class BusinessProfileSerializer(serializers.ModelSerializer):
    """Serializes business profile data for the business profile view."""

    username = serializers.CharField(source='user.username', read_only=True)
    first_name = serializers.CharField(
        source='user.first_name', read_only=True)
    last_name = serializers.CharField(source='user.last_name', read_only=True)
    type = serializers.CharField(source='user.type', read_only=True)

    class Meta:
        model = BusinessUserProfile
        fields = ['user', 'username', 'first_name', 'last_name', 'file',
                  'location', 'tel', 'description', 'working_hours', 'type']


class CustomerProfileSerializer(serializers.ModelSerializer):
    """Serializes customer profile data for the customer view."""

    username = serializers.CharField(source='user.username', read_only=True)
    first_name = serializers.CharField(
        source='user.first_name', read_only=True)
    last_name = serializers.CharField(source='user.last_name', read_only=True)
    type = serializers.CharField(source='user.type', read_only=True)
    uploaded_at = serializers.FileField(source='file', read_only=True)

    class Meta:
        model = CustomerProfile
        fields = ['user', 'username', 'first_name',
                  'last_name', 'file', 'uploaded_at', 'type']


class ProfileDetailSerializer(serializers.ModelSerializer):
    """Serializes user data for the profile detail view."""

    user = serializers.IntegerField(source='id')
    file = serializers.SerializerMethodField()
    location = serializers.CharField(
        source='business_profile.location', required=False, allow_blank=True, default='')
    tel = serializers.CharField(source='business_profile.tel',
                                required=False, allow_blank=True, default='')
    description = serializers.CharField(
        source='business_profile.description', required=False, allow_blank=True, default='')
    working_hours = serializers.CharField(
        source='business_profile.working_hours', required=False, allow_blank=True, default='')
    created_at = serializers.DateTimeField(source='date_joined')

    class Meta:
        model = User
        fields = ['user', 'username', 'first_name', 'last_name', 'file', 'location',
                  'tel', 'description', 'working_hours', 'type', 'email', 'created_at']
        read_only_fields = ['user', 'username', 'file', 'type', 'created_at']

    def update(self, instance, validated_data):
        """Updates user profile of request instance."""
        business_user_data = validated_data.pop('business_profile', {})
        if business_user_data and instance.type == User.UserType.BUSINESS:
            user_profile = instance.business_profile
            for attr, value in business_user_data.items():
                setattr(user_profile, attr, value)
            user_profile.save()
        return super().update(instance, validated_data)

    def get_file(self, obj):
        """Returns a user's profile file."""
        if obj.type == User.UserType.BUSINESS:
            file_obj = obj.business_profile.file
        elif obj.type == User.UserType.CUSTOMER:
            file_obj = obj.customer_profile.file
        else:
            return None

        if file_obj and file_obj.file:
            return file_obj.file.url

        return None
