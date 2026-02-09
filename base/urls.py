from django.urls import path
from .views import *

urlpatterns = [
    path('',home, name='home'),
    path('course/',course_, name='course'),
    path('student/',student_form, name='student_form'),
    path('enroll_list/',enroll_list, name='enroll_list'),
    path('enroll/<int:pk>/',enroll, name='enroll'),
    path('update/',update_list, name='update_list'),
    path('delete_course/<int:pk>/',delete_course, name='delete_course'),
    path('trash/',trash, name='trash'),
    path('delete_permanent/<int:pk>/',delete_permanent, name='delete_permanent'),
]