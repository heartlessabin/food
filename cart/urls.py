from django.urls import path
from .views import get_users,create_users,get_byid

urlpatterns=[
    path('users/',get_users,name='get_users'),
    path('create/',create_users,name='create_users'),
    path('getby/',get_byid,name='get_byid')
]