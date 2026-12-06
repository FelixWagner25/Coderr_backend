from django.contrib import admin
from offers_app.models import Offer, OfferDetail


class OfferAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'image', 'created_at', 'updated_at']
    list_filter = ['title', 'user', 'created_at', 'updated_at']


class OfferDetailAdmin(admin.ModelAdmin):
    list_display = ['title', 'revisions', 'delivery_time_in_days',
                    'price', 'features', 'offer_type', 'offer']
    list_filter = ['title', 'price', 'offer_type', 'offer']


admin.site.register(Offer, OfferAdmin)
admin.site.register(OfferDetail, OfferDetailAdmin)
