from django.urls import path
from .views import get_users,create_users,update_users,delete_users,get_products

urlpatterns=[
    path('food/',get_products,name='get_users'),
    path('create/',create_users,name='create_users'),
    path('update/<int:pk>',update_users,name='update_users'),
    path('delete/<int:pk>',delete_users,name='create_users'),
]