from django.contrib import admin
from profile_app.models import BusinessUserProfile, CustomerProfile, FileUpload, User


class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'type']
    list_filter = ['username', 'email', 'first_name', 'last_name']


class BusinessUserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'file', 'location',
                    'tel', 'description', 'working_hours']
    list_filter = ['user', 'location']


class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'file']
    list_filter = ['user']


admin.site.register(User, UserAdmin)
admin.site.register(BusinessUserProfile, BusinessUserProfileAdmin)
admin.site.register(CustomerProfile, CustomerProfileAdmin)
admin.site.register(FileUpload)
