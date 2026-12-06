from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from core.utilities import create_test_review, create_test_user, login_test_user, logout_test_user
from profile_app.models import User
from review_app.api.serializers import ReviewListCreateSerializer, ReviewUpdateSerializer


class ReviewTest(APITestCase):

    def setUp(self):
        self.c_user_1 = create_test_user('Customer1', User.UserType.CUSTOMER)
        self.b_user_1 = create_test_user('Business1', User.UserType.BUSINESS)
        self.c_user_2 = create_test_user('Customer2', User.UserType.CUSTOMER)
        self.b_user_2 = create_test_user('Business2', User.UserType.BUSINESS)
        self.review_1 = create_test_review(
            self.b_user_1, self.c_user_1, 5, 'Five stars')
        self.review_2 = create_test_review(
            self.b_user_2, self.c_user_2, 4, 'Four stars')
        self.review_3 = create_test_review(
            self.b_user_1, self.c_user_2, 3, 'Three stars')
        self.client = APIClient()

    def test_list_all_200(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        expected_data = [ReviewListCreateSerializer(self.review_1).data, ReviewListCreateSerializer(
            self.review_2).data, ReviewListCreateSerializer(self.review_3).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_all_401(self):
        logout_test_user(self)
        url = reverse('review-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_filter_business_user_200(self):
        url = reverse(
            'review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(
            url, {'business_user_id': self.b_user_1.id})
        expected_data = [ReviewListCreateSerializer(
            self.review_1).data, ReviewListCreateSerializer(self.review_3).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_filter_business_user_and_reviewer_200(self):
        url = reverse(
            'review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(
            url, {'business_user_id': self.b_user_1.id, 'reviewer_id': self.c_user_2.id})
        expected_data = [ReviewListCreateSerializer(self.review_3).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_ordering_updated_at_200(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url, {'ordering': 'updated_at'})
        expected_data = [ReviewListCreateSerializer(self.review_1).data, ReviewListCreateSerializer(
            self.review_2).data, ReviewListCreateSerializer(self.review_3).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_ordering_rating_200(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url, {'ordering': '-rating'})
        expected_data = [ReviewListCreateSerializer(self.review_1).data, ReviewListCreateSerializer(
            self.review_2).data, ReviewListCreateSerializer(self.review_3).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_ordering_rating_reverse_200(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url, {'ordering': 'rating'})
        expected_data = [ReviewListCreateSerializer(self.review_3).data, ReviewListCreateSerializer(
            self.review_2).data, ReviewListCreateSerializer(self.review_1).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_create_201(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.post(
            url, data={'business_user': self.b_user_2.id, 'rating': 4, 'description': 'Schön'})
        expected_data = ReviewListCreateSerializer(self.review_1).data
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data.keys(), expected_data.keys())

    def test_create_missing_data_400(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.post(
            url, data={'business_user': self.b_user_2.id, 'description': 'Schön'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_invalid_business_user_400(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response = self.client.post(
            url, data={'business_user': self.c_user_2.id, 'rating': 4, 'description': 'Schön'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_doubled_review_400(self):
        url = reverse('review-list')
        login_test_user(self, self.c_user_1)
        response_1 = self.client.post(
            url, data={'business_user': self.b_user_2.id, 'rating': 4, 'description': 'Schön'})
        response_2 = self.client.post(
            url, data={'business_user': self.b_user_2.id, 'rating': 4, 'description': 'Schön'})
        self.assertEqual(response_2.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_401(self):
        url = reverse('review-list')
        logout_test_user(self)
        response = self.client.post(
            url, data={'business_user': self.b_user_2.id, 'rating': 4, 'description': 'Schön'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_no_customer_403(self):
        url = reverse('review-list')
        login_test_user(self, self.b_user_1)
        response = self.client.post(
            url, data={'business_user': self.c_user_2.id, 'rating': 4, 'description': 'Schön'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_retrieve_405(self):
        url = reverse('review-detail', kwargs={'id': self.review_1.id})
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code,
                         status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_update_200(self):
        url = reverse('review-detail', kwargs={'id': 1})
        login_test_user(self, self.c_user_1)
        response = self.client.patch(
            url, data={'rating': 4, 'description': 'Update: Schön'})
        expected_data = ReviewUpdateSerializer(self.review_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.keys(), expected_data.keys())

    def test_update_invalid_data_400(self):
        url = reverse('review-detail', kwargs={'id': 1})
        login_test_user(self, self.c_user_1)
        response = self.client.patch(
            url, data={'rating': 6, 'description': 'Update: Schön'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_401(self):
        logout_test_user(self)
        url = reverse('review-detail', kwargs={'id': 1})
        response = self.client.patch(
            url, data={'rating': 4, 'description': 'Update: Schön'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_update_403(self):
        url = reverse('review-detail', kwargs={'id': 1})
        login_test_user(self, self.c_user_2)
        response = self.client.patch(
            url, data={'rating': 4, 'description': 'Update: Schön'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_404(self):
        not_found_id = 1024
        url = reverse('review-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.c_user_1)
        response = self.client.patch(
            url, data={'rating': 4, 'description': 'Update: Schön'})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_204(self):
        url = reverse('review-detail', kwargs={'id': 1})
        login_test_user(self, self.c_user_1)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_401(self):
        logout_test_user(self)
        url = reverse('review-detail', kwargs={'id': 1})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_delete_403(self):
        url = reverse('review-detail', kwargs={'id': 1})
        login_test_user(self, self.c_user_2)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_404(self):
        not_found_id = 1024
        url = reverse('review-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.c_user_1)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
