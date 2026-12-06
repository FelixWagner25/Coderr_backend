from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class UserType(models.TextChoices):
        BUSINESS = 'business', 'Business'
        CUSTOMER = 'customer', 'Customer'

    type = models.CharField(max_length=8, choices=UserType.choices)

    def __str__(self):
        return f'{self.first_name} {self.last_name} @{self.username}'


class FileUpload(models.Model):
    file = models.FileField(upload_to='uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)


class BusinessUserProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="business_profile")
    file = models.ForeignKey(
        FileUpload, on_delete=models.SET_NULL, null=True, blank=True)
    location = models.TextField(max_length=255, blank=True)
    tel = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    working_hours = models.CharField(max_length=63, blank=True)

    def __str__(self):
        return 'Business User Profile @' + f'{self.user}'


class CustomerProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="customer_profile")
    file = models.ForeignKey(
        FileUpload, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return 'Customer Profile @' + f'{self.user}'
