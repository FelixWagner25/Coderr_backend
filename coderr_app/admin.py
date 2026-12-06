from django.contrib import admin
from .models import BusinessUserProfile, CustomerProfile, FileUpload, Offer, OfferDetail, Order, Review, User


class ReviewAdmin(admin.ModelAdmin):
    list_display = ['business_user', 'reviewer',
                    'rating', 'created_at', 'updated_at']
    list_filter = ['business_user', 'reviewer',
                   'rating', 'created_at', 'updated_at']


admin.site.register(Review, ReviewAdmin)
