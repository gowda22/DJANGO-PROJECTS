from django.contrib import admin
from .models import Course, Enrollment, Student


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "duration", "fees", "created_at")
    search_fields = ("name",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "joined_on")
    search_fields = ("full_name", "email", "phone")


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "enrollment_date", "status")
    list_filter = ("status", "course")
