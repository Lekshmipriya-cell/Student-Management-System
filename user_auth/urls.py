from django.urls import path
from .views import *

urlpatterns = [
    path('',login_, name='login_'),
    path('logout/',logout_, name='logout_'),
    path('register/',register, name='register'),
    path('profile/',profile, name='profile'),
    path('reset/',reset, name='reset'),
    path('forget_psswd/',forget_psswd, name='forget_psswd'),
    path('new_password/',new_password, name='new_password'),
]