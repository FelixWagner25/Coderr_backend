from rest_framework import permissions


class IsUserTypeCustomer(permissions.BasePermission):
    '''Grants access to users of type customer.'''

    def has_permission(self, request, view):
        '''True if user has type customer, otherwise false.'''
        return request.user.type == 'customer'


class IsUserTypeBusinessUser(permissions.BasePermission):
    '''Grants access to users of type business.'''

    def has_permission(self, request, view):
        '''True if user has type business, otherwise false.'''
        return request.user.type == 'business'


class IsOrderBusinessUser(permissions.BasePermission):
    '''Grants access to order object if user has type business user.'''

    def has_object_permission(self, request, view, obj):
        '''True if user has type business user, otherwise false.'''
        return request.user == obj.business_user


class IsReviewer(permissions.BasePermission):
    '''Grants access if user is object's reviewer.'''

    def has_object_permission(self, request, view, obj):
        '''True if user is object's reviewer, otherwise false.'''
        return request.user == obj.reviewer


class IsObjectCreator(permissions.BasePermission):
    '''Grants access if user is object's creator.'''

    def has_object_permission(self, request, view, obj):
        '''True if user is object's user, otherwise false.'''
        return request.user == obj.user


class IsProfileOwner(permissions.BasePermission):
    '''Grants access if user is user profile owner.'''

    def has_object_permission(self, request, view, obj):
        '''True if user is equal to user object, otherwise false.'''
        return request.user == obj
