from django.contrib import admin
from order_app.models import Order


class OrderAdmin(admin.ModelAdmin):
    list_display = ['title', 'customer_user', 'business_user',  'revisions', 'delivery_time_in_days',
                    'price', 'features', 'offer_type', 'status', 'created_at', 'updated_at']
    list_filter = ['title', 'customer_user', 'business_user', 'price',
                   'status', 'created_at', 'updated_at']


admin.site.register(Order, OrderAdmin)
