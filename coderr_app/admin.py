from django.contrib import admin
from .models import BusinessUserProfile, CustomerProfile, FileUpload, Offer, OfferDetail, Order, Review, User


class ReviewAdmin(admin.ModelAdmin):
    list_display = ['business_user', 'reviewer',
                    'rating', 'created_at', 'updated_at']
    list_filter = ['business_user', 'reviewer',
                   'rating', 'created_at', 'updated_at']


class OrderAdmin(admin.ModelAdmin):
    list_display = ['title', 'customer_user', 'business_user',  'revisions', 'delivery_time_in_days',
                    'price', 'features', 'offer_type', 'status', 'created_at', 'updated_at']
    list_filter = ['title', 'customer_user', 'business_user', 'price',
                   'status', 'created_at', 'updated_at']


admin.site.register(Review, ReviewAdmin)
admin.site.register(Order, OrderAdmin)
