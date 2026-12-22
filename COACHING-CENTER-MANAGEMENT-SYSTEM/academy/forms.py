import re

from django import forms
from .models import Course, Enrollment, Student


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["name", "duration", "fees", "description"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError("Course name must contain at least 2 characters.")
        return name


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["full_name", "email", "phone", "address"]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_full_name(self):
        full_name = self.cleaned_data["full_name"].strip()
        if len(full_name) < 2:
            raise forms.ValidationError("Student name must contain at least 2 characters.")
        return full_name

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip().replace(" ", "").replace("-", "")
        if not re.fullmatch(r"\d{10,15}", phone):
            raise forms.ValidationError("Enter a phone number containing 10 to 15 digits.")
        return phone


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ["student", "course", "enrollment_date", "status"]
        widgets = {
            "enrollment_date": forms.DateInput(attrs={"type": "date"}),
        }
