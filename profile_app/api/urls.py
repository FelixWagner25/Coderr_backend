from django.urls import path
from profile_app.api.views import BusinessProfileView, CustomerProfileView, ProfileDetailView


urlpatterns = [
    path('profiles/business/', BusinessProfileView.as_view(),
         name='business-profile-list'),
    path('profiles/customer/', CustomerProfileView.as_view(),
         name='customer-profile-list'),
    path('profile/<int:pk>/', ProfileDetailView.as_view(), name='profile-detail'),
]
