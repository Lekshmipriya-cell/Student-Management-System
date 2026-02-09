from django.contrib import admin
from .models import course

class CourseAdmin(admin.ModelAdmin):
    list_display = ['id','course_name','course_code']
    search_fields = ('course_name','course_code')
    ordering = ('course_code',)
admin.site.register(course,CourseAdmin)
