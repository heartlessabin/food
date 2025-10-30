from django.urls import path
from .views import mailSend

urlpatterns=[
    path('users/',mailSend,name='mailSend')
]