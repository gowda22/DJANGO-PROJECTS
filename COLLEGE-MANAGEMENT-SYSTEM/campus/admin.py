from django.contrib import admin
from .models import Department,Course,Faculty,Student,Attendance
admin.site.register([Department,Course,Faculty,Student,Attendance])
