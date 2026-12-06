from rest_framework.authtoken.models import Token
from profile_app.models import BusinessUserProfile, CustomerProfile, User
# from offer_app.models import Offer, OfferDetail
# from order_app.models import Order
# from review_app.models import Review


def create_test_user(username, user_type: User.UserType):
    return User.objects.create_user(username=username, password='asdasd', type=user_type)


def login_test_user(self, test_user):
    self.client.logout()
    self.token, created = Token.objects.get_or_create(user=test_user)
    self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)


def logout_test_user(self):
    self.client.logout()


def create_test_business_profile(user, file=None, location='Hannover', description='', tel='0511 1234 5678', working_hours='9:00 - 17:00'):
    return BusinessUserProfile.objects.create(
        user=user, file=file, location=location, tel=tel, description=description, working_hours=working_hours)


def create_test_customer_profile(user, file=None):
    return CustomerProfile.objects.create(user=user, file=file)


# def create_test_review(business_user, reviewer, rating, description):
#     return Review.objects.create(
#         business_user=business_user, reviewer=reviewer, rating=rating, description=description)


# def create_test_offer(user, title, image=None, description=''):
#     return Offer.objects.create(
#         user=user, title=title, image=image, description=description)


# def create_test_offer_detail(title, revisions, delivery_time_in_days, price, features, offer_type: OfferDetail.OfferType, offer):
#     return OfferDetail.objects.create(title=title, revisions=revisions, delivery_time_in_days=delivery_time_in_days, price=price, features=features, offer_type=offer_type, offer=offer)


# def create_test_order(customer_user, business_user, title, revisions, delivery_time_in_days, price, features, offer_type: OfferDetail.OfferType, status=Order.OrderStatus.IN_PROGRESS):
#     return Order.objects.create(customer_user=customer_user, business_user=business_user, title=title, revisions=revisions, delivery_time_in_days=delivery_time_in_days, price=price, features=features, offer_type=offer_type, status=status)
