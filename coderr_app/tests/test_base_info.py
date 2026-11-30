from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from rest_framework.authtoken.models import Token
from ..models import BusinessUserProfile, FileUpload, Offer, OfferDetail, Review, User
from ..api.serializers import BaseInfoSerializer


class BaseInfoTest(APITestCase):
    def setUp(self):
        self.c_user_1 = self.create_test_user('Customer1', 'customer')
        self.b_user_1 = self.create_test_user('BusinessUser1', 'business')
        self.b_user_2 = self.create_test_user('BusinessUser2', 'business')
        self.business_profile_1 = self.create_test_business_profile(
            self.b_user_1, description='Business 1')
        self.business_profile_2 = self.create_test_business_profile(
            self.b_user_2, description='Business 2')
        self.offer_1 = self.create_test_offer(self.b_user_1, 'Offer 1')
        self.offer_2 = self.create_test_offer(self.b_user_1, 'Offer 2')
        self.review_1 = self.create_test_review(
            self.b_user_1, self.c_user_1, 4, 'Schön')
        self.review_2 = self.create_test_review(
            self.b_user_1, self.c_user_1, 5, 'Top')
        self.client = APIClient()

    def create_test_user(self, username, user_type: User.UserType):
        return User.objects.create_user(username=username, password='asdasd', type=user_type)

    def login_test_user(self, test_user):
        self.client.logout()
        self.token, created = Token.objects.get_or_create(user=test_user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

    def logout_test_user(self):
        self.client.logout

    def create_test_business_profile(self, business_user, file=None, location='Hannover', description='', tel='0511 1234 5678', working_hours='9:00 - 17:00'):
        return BusinessUserProfile.objects.create(
            user=business_user, file=file, location=location, tel=tel, description=description, working_hours=working_hours)

    def create_test_review(self, business_user, reviewer, rating, description):
        return Review.objects.create(
            business_user=business_user, reviewer=reviewer, rating=rating, description=description)

    def create_test_offer(self, business_user, title, image=None, description=''):
        return Offer.objects.create(
            user=business_user, title=title, image=image, description=description)

    def test_200(self):
        url = reverse('base-info-list')
        self.login_test_user(self.c_user_1)
        response = self.client.get(url)
        expected_data = BaseInfoSerializer(instance={}).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.keys(), expected_data.keys())
        self.assertEqual(response.data['average_rating'], 4.5)
