from django.db import models
from django.contrib.auth.models import User


class course(models.Model):
    course_name = models.CharField(max_length=25)
    course_code = models.IntegerField(unique = True)
    

class Student(models.Model):
    user = models.ForeignKey(User,on_delete = models.CASCADE)
   
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    email = models.EmailField(null=True, blank=True)
    contact = models.IntegerField(default=0000000000)        
    address = models.TextField(max_length=200)
    branch = models.CharField(max_length=20)
    
    
# class Update(models.Model):
#     user = models.ForeignKey(User,on_delete = models.CASCADE)
  
#     first_name = models.CharField(max_length=20)
#     last_name = models.CharField(max_length=20)
#     email = models.EmailField(null=True, blank=True)
#     contact = models.IntegerField(default=0000000000)        
#     address = models.TextField(max_length=200)
#     branch = models.CharField(max_length=20)
#     is_delete = models.BooleanField(default = False)

class CourseStudent(models.Model):
    student  = models.ForeignKey(Student, on_delete = models.CASCADE)
    course = models.ForeignKey(course, on_delete = models.CASCADE)
    is_delete = models.BooleanField(default = False)