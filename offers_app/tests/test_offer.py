from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from core.utilities import create_test_offer, create_test_offer_detail, create_test_user, login_test_user, logout_test_user
from offers_app.models import OfferDetail
from profile_app.models import FileUpload,  User
from offers_app.api.serializers import OfferListSerializer, OfferRetrieveSerializer, OfferCreateUpdateSerializer


class OfferTest(APITestCase):

    def setUp(self):
        self.c_user_1 = create_test_user('Customer1', User.UserType.CUSTOMER)
        self.b_user_1 = create_test_user('BUser1', User.UserType.BUSINESS)
        self.b_user_2 = create_test_user('BUser2', User.UserType.BUSINESS)
        self.image = FileUpload.objects.create(file='uploads/testBild.png')
        self.offer_1 = create_test_offer(
            self.b_user_1, 'Offer 1', self.image, '')
        self.offer_detail_1 = create_test_offer_detail('Detail 1', 4, 24, 100.00, [
                                                       'feat1'], offer_type=OfferDetail.OfferType.BASIC, offer=self.offer_1)
        self.offer_detail_2 = create_test_offer_detail('Detail 1', 5, 32, 200.00, [
                                                       'feat1', 'feat2'], offer_type=OfferDetail.OfferType.STANDARD, offer=self.offer_1)
        self.offer_detail_3 = create_test_offer_detail('Detail 1', 6, 48, 300.00, [
                                                       'feat1', 'feat2', 'feat3'], offer_type=OfferDetail.OfferType.PREMIUM, offer=self.offer_1)
        self.client = APIClient()

    def test_list_200(self):
        url = reverse('offer-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_list_400(self):
        url = reverse('offer-list')
        login_test_user(self, self.c_user_1)
        response = self.client.get(url, data={'unknown_param': 'abc'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_201(self):
        url = reverse('offer-list')
        login_test_user(self, self.b_user_1)
        response = self.client.post(url, data={
            "title": "Grafikdesign-Paket",
            "image": None,
            "description": "Ein umfassendes Grafikdesign-Paket für Unternehmen.",
            "details": [
                {
                    "title": "Basic Design",
                    "revisions": 2,
                    "delivery_time_in_days": 5,
                    "price": 100,
                    "features": [
                        "Logo Design",
                        "Visitenkarte"
                    ],
                    "offer_type": "basic"
                },
                {
                    "title": "Standard Design",
                    "revisions": 5,
                    "delivery_time_in_days": 7,
                    "price": 200,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier"
                    ],
                    "offer_type": "standard"
                },
                {
                    "title": "Premium Design",
                    "revisions": 10,
                    "delivery_time_in_days": 10,
                    "price": 500,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier",
                        "Flyer"
                    ],
                    "offer_type": "premium"
                }]
        })
        expected_data = OfferCreateUpdateSerializer(self.offer_1).data
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data.keys(), expected_data.keys())
        self.assertEqual(response.data['title'], 'Grafikdesign-Paket')

    def test_create_missing_detail_400(self):
        url = reverse('offer-list')
        login_test_user(self, self.b_user_1)
        response = self.client.post(url, data={
            "title": "Grafikdesign-Paket",
            "image": None,
            "description": "Ein umfassendes Grafikdesign-Paket für Unternehmen.",
            "details": [
                {
                    "title": "Standard Design",
                    "revisions": 5,
                    "delivery_time_in_days": 7,
                    "price": 200,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier"
                    ],
                    "offer_type": "standard"
                },
                {
                    "title": "Premium Design",
                    "revisions": 10,
                    "delivery_time_in_days": 10,
                    "price": 500,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier",
                        "Flyer"
                    ],
                    "offer_type": "premium"
                }]
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_doubbled_status_400(self):
        url = reverse('offer-list')
        login_test_user(self, self.b_user_1)
        response = self.client.post(url, data={
            "title": "Grafikdesign-Paket",
            "image": None,
            "description": "Ein umfassendes Grafikdesign-Paket für Unternehmen.",
            "details": [
                {
                    "title": "Basic Design",
                    "revisions": 2,
                    "delivery_time_in_days": 5,
                    "price": 100,
                    "features": [
                        "Logo Design",
                        "Visitenkarte"
                    ],
                    "offer_type": "standard"
                },
                {
                    "title": "Standard Design",
                    "revisions": 5,
                    "delivery_time_in_days": 7,
                    "price": 200,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier"
                    ],
                    "offer_type": "standard"
                },
                {
                    "title": "Premium Design",
                    "revisions": 10,
                    "delivery_time_in_days": 10,
                    "price": 500,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier",
                        "Flyer"
                    ],
                    "offer_type": "premium"
                }]
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_401(self):
        logout_test_user(self)
        url = reverse('offer-list')
        response = self.client.post(url, data={
            "title": "Grafikdesign-Paket",
            "image": None,
            "description": "Ein umfassendes Grafikdesign-Paket für Unternehmen.",
            "details": [
                {
                    "title": "Basic Design",
                    "revisions": 2,
                    "delivery_time_in_days": 5,
                    "price": 100,
                    "features": [
                        "Logo Design",
                        "Visitenkarte"
                    ],
                    "offer_type": "basic"
                },
                {
                    "title": "Standard Design",
                    "revisions": 5,
                    "delivery_time_in_days": 7,
                    "price": 200,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier"
                    ],
                    "offer_type": "standard"
                },
                {
                    "title": "Premium Design",
                    "revisions": 10,
                    "delivery_time_in_days": 10,
                    "price": 500,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier",
                        "Flyer"
                    ],
                    "offer_type": "premium"
                }]
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_403(self):
        url = reverse('offer-list')
        login_test_user(self, self.c_user_1)
        response = self.client.post(url, data={
            "title": "Grafikdesign-Paket",
            "image": None,
            "description": "Ein umfassendes Grafikdesign-Paket für Unternehmen.",
            "details": [
                {
                    "title": "Basic Design",
                    "revisions": 2,
                    "delivery_time_in_days": 5,
                    "price": 100,
                    "features": [
                        "Logo Design",
                        "Visitenkarte"
                    ],
                    "offer_type": "basic"
                },
                {
                    "title": "Standard Design",
                    "revisions": 5,
                    "delivery_time_in_days": 7,
                    "price": 200,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier"
                    ],
                    "offer_type": "standard"
                },
                {
                    "title": "Premium Design",
                    "revisions": 10,
                    "delivery_time_in_days": 10,
                    "price": 500,
                    "features": [
                        "Logo Design",
                        "Visitenkarte",
                        "Briefpapier",
                        "Flyer"
                    ],
                    "offer_type": "premium"
                }]
        })
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_retrieve_200(self):
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['min_price'], 100.00)

    def test_retrieve_401(self):
        logout_test_user(self)
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_retrieve_404(self):
        not_found_id = 1023
        url = reverse('offer-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.c_user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_200(self):
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        login_test_user(self, self.b_user_1)
        response = self.client.patch(url, data={'title': 'Test Update Offer'})
        expected_data = OfferCreateUpdateSerializer(
            self.offer_1, context={'request': response.renderer_context['request']}).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.keys(), expected_data.keys())
        self.assertEqual(response.data['title'], 'Test Update Offer')

    def test_update_incomplete_data_400(self):
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        login_test_user(self, self.b_user_1)
        response = self.client.patch(url, data={'title': 'Test Update Offer', 'details': [
                                     {'title': 'Incomplete detail'}]})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_401(self):
        logout_test_user(self)
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        response = self.client.patch(url, data={'title': 'Test Update Offer'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_update_403(self):
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        login_test_user(self, self.b_user_2)
        response = self.client.patch(url, data={'title': 'Test Update Offer'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_404(self):
        not_found_id = 1023
        url = reverse('offer-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.b_user_1)
        response = self.client.patch(url, data={'title': 'Test Update Offer'})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_destroy_204(self):
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        login_test_user(self, self.b_user_1)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(response.data, None)

    def test_destroy_401(self):
        logout_test_user(self)
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_destroy_403(self):
        url = reverse('offer-detail', kwargs={'id': self.offer_1.id})
        login_test_user(self, self.b_user_2)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_404(self):
        not_found_id = 1023
        url = reverse('offer-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.b_user_1)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
