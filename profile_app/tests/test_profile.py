from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from profile_app.models import FileUpload, User
from profile_app.api.serializers import BusinessProfileSerializer, CustomerProfileSerializer, ProfileDetailSerializer
from core.utilities import create_test_business_profile, create_test_customer_profile, create_test_user, login_test_user, logout_test_user


class ProfileTest(APITestCase):

    def setUp(self):
        self.image = FileUpload.objects.create(file='uploads/testBild.png')
        self.c_user_1 = create_test_user('Customer1', User.UserType.CUSTOMER)
        self.c_user_2 = create_test_user('Customer2', User.UserType.CUSTOMER)
        self.b_user_1 = create_test_user('Business1', User.UserType.BUSINESS)
        self.b_user_2 = create_test_user('Business2', User.UserType.BUSINESS)
        self.c_user_profile_1 = create_test_customer_profile(
            self.c_user_1, self.image)
        self.c_user_profile_2 = create_test_customer_profile(self.c_user_2)
        self.b_user_profile_1 = create_test_business_profile(self.b_user_1)
        self.b_user_profile_2 = create_test_business_profile(
            self.b_user_2, self.image)
        self.client = APIClient()

    def test_list_business_200(self):
        url = reverse('business-profile-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        expected_data = [BusinessProfileSerializer(
            self.b_user_profile_1).data, BusinessProfileSerializer(self.b_user_profile_2).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_business_401(self):
        logout_test_user(self)
        url = reverse('business-profile-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_customer_200(self):
        url = reverse('customer-profile-list')
        login_test_user(self, self.b_user_1)
        response = self.client.get(url)
        expected_data = [CustomerProfileSerializer(
            self.c_user_profile_1).data, CustomerProfileSerializer(self.c_user_profile_2).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_customer_401(self):
        logout_test_user(self)
        url = reverse('customer-profile-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_retrieve_busniness_200(self):
        url = reverse('profile-detail',
                      kwargs={'pk': self.b_user_1.id})
        login_test_user(self, self.b_user_1)
        response = self.client.get(url)
        expected_data = ProfileDetailSerializer(self.b_user_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)
        self.assertEqual(response.data['file'], None)

    def test_retrieve_customer_200(self):
        url = reverse('profile-detail',
                      kwargs={'pk': self.c_user_1.id})
        login_test_user(self, self.b_user_1)
        response = self.client.get(url)
        expected_data = ProfileDetailSerializer(self.c_user_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)
        self.assertEqual(response.data['file'], self.image.file.url)

    def test_retrieve_business_401(self):
        self.client.logout()
        url = reverse('profile-detail',
                      kwargs={'pk': self.b_user_1.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_retrieve_404(self):
        not_found_id = 1023
        url = reverse('profile-detail',
                      kwargs={'pk': not_found_id})
        login_test_user(self, self.b_user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_business_200(self):
        url = reverse('profile-detail',
                      kwargs={'pk': self.b_user_1.id})
        login_test_user(self, self.b_user_1)
        response = self.client.patch(
            url, data={'first_name': 'Max', 'last_name': 'Mustermann'})
        expected_data = ProfileDetailSerializer(self.b_user_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.keys(), expected_data.keys())
        self.assertEqual(response.data['first_name'], 'Max')

    def test_update_customer_200(self):
        url = reverse('profile-detail',
                      kwargs={'pk': self.c_user_1.id})
        login_test_user(self, self.c_user_1)
        response = self.client.patch(
            url, data={'first_name': 'Max', 'last_name': 'Mustermann'})
        expected_data = ProfileDetailSerializer(self.c_user_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.keys(), expected_data.keys())
        self.assertEqual(response.data['first_name'], 'Max')

    def test_update_401(self):
        logout_test_user(self)
        url = reverse('profile-detail',
                      kwargs={'pk': self.c_user_1.id})
        response = self.client.patch(
            url, data={'first_name': 'Max', 'last_name': 'Mustermann'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_update_403(self):
        url = reverse('profile-detail',
                      kwargs={'pk': self.b_user_1.id})
        login_test_user(self, self.c_user_1)
        response = self.client.patch(
            url, data={'first_name': 'Max', 'last_name': 'Mustermann'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_404(self):
        not_found_id = 1023
        url = reverse('profile-detail',
                      kwargs={'pk': not_found_id})
        login_test_user(self, self.c_user_1)
        response = self.client.patch(
            url, data={'first_name': 'Max', 'last_name': 'Mustermann'})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
