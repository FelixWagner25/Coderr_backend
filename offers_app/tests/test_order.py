from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from core.utilities import create_test_offer, create_test_offer_detail, create_test_order, create_test_user, login_test_user, logout_test_user
from orders_app.api.serializers import OrderCreateSerializer, OrderListSerializer, OrderUpdateSerializer
from orders_app.models import Order
from offers_app.models import OfferDetail
from profile_app.models import FileUpload, User


class OrderTest(APITestCase):
    def setUp(self):
        self.c_user = create_test_user('Customer', User.UserType.CUSTOMER)
        self.b_user = create_test_user('Business User', User.UserType.BUSINESS)
        self.image = FileUpload.objects.create(file='uploads/testBild.png')
        self.offer = create_test_offer(self.b_user, 'Test Offer', self.image)
        self.offer_detail_basic = create_test_offer_detail('Offer Detail Basic', 2, 5, 100.00, [
                                                           'feat1, feat2'], OfferDetail.OfferType.BASIC, offer=self.offer)
        self.order_1 = create_test_order(self.c_user, self.b_user, 'Order 1', 2, 5, 100.00, [
            'feat1', 'feat2'], OfferDetail.OfferType.BASIC)
        self.order_2 = create_test_order(self.c_user, self.b_user, 'Order 2', 2, 5, 100.00, [
            'feat1', 'feat2'], OfferDetail.OfferType.BASIC)
        self.order_3 = create_test_order(self.c_user, self.b_user, 'Order 1', 2, 5, 100.00, [
            'feat1', 'feat2'], OfferDetail.OfferType.BASIC, status=Order.OrderStatus.COMPLETED)
        self.client = APIClient()

    def test_list_get_200(self):
        url = reverse('order-list')
        login_test_user(self, self.c_user)
        response = self.client.get(url)
        expected_data = [OrderListSerializer(self.order_1).data, OrderListSerializer(
            self.order_2).data, OrderListSerializer(self.order_3).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_get_logged_out_401(self):
        url = reverse('order-list')
        logout_test_user(self)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_201(self):
        url = reverse('order-list')
        login_test_user(self, self.c_user)
        response = self.client.post(
            url, data={'offer_detail_id': self.offer_detail_basic.id})
        expected_data = OrderCreateSerializer(self.order_1).data
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data.keys(), expected_data.keys())

    def test_create_400(self):
        url = reverse('order-list')
        login_test_user(self, self.c_user)
        response = self.client.post(
            url, data={'offer_detail_id': 'x'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_401(self):
        url = reverse('order-list')
        logout_test_user(self)
        response = self.client.post(
            url, data={'offer_detail_id': self.offer_detail_basic.id})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_403(self):
        url = reverse('order-list')
        login_test_user(self, self.b_user)
        response = self.client.post(
            url, data={'offer_detail_id': self.offer_detail_basic.id})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_create_404(self):
        url = reverse('order-list')
        login_test_user(self, self.c_user)
        not_found_id = self.offer_detail_basic.id + 2
        response = self.client.post(
            url, data={'offer_detail_id': not_found_id})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_200(self):
        url = reverse('order-detail', kwargs={'id': self.order_1.id})
        login_test_user(self, self.b_user)
        response = self.client.patch(
            url, data={'status': Order.OrderStatus.COMPLETED})
        expected_data = OrderUpdateSerializer(self.order_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.keys(), expected_data.keys())

    def test_update_400(self):
        url = reverse('order-detail', kwargs={'id': self.order_1.id})
        login_test_user(self, self.b_user)
        response = self.client.patch(
            url, data={'status': 'asdfasd'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_401(self):
        url = reverse('order-detail', kwargs={'id': self.order_1.id})
        logout_test_user(self)
        response = self.client.patch(
            url, data={'status': Order.OrderStatus.COMPLETED})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_update_403(self):
        url = reverse('order-detail', kwargs={'id': self.order_1.id})
        login_test_user(self, self.c_user)
        response = self.client.patch(
            url, data={'status': Order.OrderStatus.COMPLETED})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_404(self):
        not_found_id = 1024
        url = reverse('order-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.b_user)
        response = self.client.patch(
            url, data={'status': Order.OrderStatus.COMPLETED})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_count_200(self):
        url = reverse(
            'order-count', kwargs={'business_user_id': self.b_user.id})
        login_test_user(self, self.b_user)
        respone = self.client.get(url)
        expected_order_count = 2
        self.assertEqual(respone.status_code, status.HTTP_200_OK)
        self.assertEqual(respone.data['order_count'], expected_order_count)

    def test_count_401(self):
        url = reverse(
            'order-count', kwargs={'business_user_id': self.b_user.id})
        logout_test_user(self)
        respone = self.client.get(url)
        self.assertEqual(respone.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_count_404(self):
        not_found_id = 1024
        url = reverse(
            'order-count', kwargs={'business_user_id': not_found_id})
        login_test_user(self, self.b_user)
        respone = self.client.get(url)
        self.assertEqual(respone.status_code, status.HTTP_404_NOT_FOUND)

    def test_completed_count_200(self):
        url = reverse(
            'completed-order-count', kwargs={'business_user_id': self.b_user.id})
        login_test_user(self, self.b_user)
        respone = self.client.get(url)
        expected_order_count = 1
        self.assertEqual(respone.status_code, status.HTTP_200_OK)
        self.assertEqual(
            respone.data['completed_order_count'], expected_order_count)

    def test_completed_count_401(self):
        url = reverse(
            'completed-order-count', kwargs={'business_user_id': self.b_user.id})
        logout_test_user(self)
        respone = self.client.get(url)
        self.assertEqual(respone.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_completed_count_404(self):
        not_found_id = 1024
        url = reverse(
            'completed-order-count', kwargs={'business_user_id': not_found_id})
        login_test_user(self, self.b_user)
        respone = self.client.get(url)
        self.assertEqual(respone.status_code, status.HTTP_404_NOT_FOUND)

    def test_retrieve(self):
        url = reverse(
            'order-detail', kwargs={'id': 1023})
        login_test_user(self, self.b_user)
        response = self.client.get(url)
        self.assertEqual(response.status_code,
                         status.HTTP_405_METHOD_NOT_ALLOWED)
