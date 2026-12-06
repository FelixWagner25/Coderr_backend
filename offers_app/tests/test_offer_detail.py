from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from core.utilities import create_test_offer, create_test_offer_detail, create_test_user, login_test_user, logout_test_user
from offers_app.api.serializers import OfferDetailSerializer
from offers_app.models import OfferDetail
from profile_app.models import FileUpload


class OfferDetailTest(APITestCase):

    def setUp(self):
        self.c_user_1 = create_test_user('testCustomer1', 'customer')
        self.image = FileUpload.objects.create(file='uploads/testBild.png')
        self.offer_1 = create_test_offer(self.c_user_1, 'Offer 1', self.image)
        self.offer_detail_1 = create_test_offer_detail('Offer Detail 1', 4, 24, 100.00, [
                                                       'feat1', 'feat2'], OfferDetail.OfferType.BASIC, self.offer_1)
        self.client = APIClient()

    def test_retrieve_200(self):
        url = reverse('offerdetail', kwargs={'id': self.offer_detail_1.id})
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        expected_data = OfferDetailSerializer(self.offer_detail_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_retrieve_401(self):
        url = reverse('offerdetail', kwargs={'id': self.offer_detail_1.id})
        logout_test_user(self)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_retrieve_404(self):
        not_found_id = 1023
        url = reverse('offerdetail', kwargs={'id': not_found_id})
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
