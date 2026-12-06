from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from core.utilities import create_test_business_profile, create_test_offer, create_test_review, create_test_user, login_test_user
from base_info_app.api.serializers import BaseInfoSerializer
from profile_app.models import User


class BaseInfoTest(APITestCase):
    def setUp(self):
        self.c_user_1 = create_test_user('Customer1', User.UserType.CUSTOMER)
        self.b_user_1 = create_test_user('BUser1', User.UserType.BUSINESS)
        self.b_user_2 = create_test_user('BUser2', User.UserType.BUSINESS)
        self.business_profile_1 = create_test_business_profile(
            self.b_user_1, description='Business 1')
        self.business_profile_2 = create_test_business_profile(
            self.b_user_2, description='Business 2')
        self.offer_1 = create_test_offer(self.b_user_1, 'Offer 1')
        self.offer_2 = create_test_offer(self.b_user_1, 'Offer 2')
        self.review_1 = create_test_review(
            self.b_user_1, self.c_user_1, 4, 'Schön')
        self.review_2 = create_test_review(
            self.b_user_1, self.c_user_1, 5, 'Top')
        self.client = APIClient()

    def test_200(self):
        url = reverse('base-info-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        expected_data = BaseInfoSerializer(instance={}).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.keys(), expected_data.keys())
        self.assertEqual(response.data['average_rating'], 4.5)
