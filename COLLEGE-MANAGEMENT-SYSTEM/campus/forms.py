from django import forms
from django.contrib.auth.models import User
from .models import *
class F(forms.ModelForm):
 def __init__(self,*a,**k):
  super().__init__(*a,**k)
  for x in self.fields.values(): x.widget.attrs["class"]="field"
class DepartmentForm(F):
 class Meta: model=Department; fields="__all__"
class CourseForm(F):
 class Meta: model=Course; fields="__all__"
class AttendanceForm(F):
 class Meta: model=Attendance; fields="__all__"
class AccountForm(forms.Form):
 username=forms.CharField(); first_name=forms.CharField(); last_name=forms.CharField(required=False); email=forms.EmailField(); password=forms.CharField(widget=forms.PasswordInput)
class StudentForm(F):
 account=AccountForm()
 class Meta: model=Student; fields=["enrollment","course","semester","phone","joined"]
 def save(self,commit=True):
  obj=super().save(False); a=self.data
  u=User.objects.create_user(a["account-username"],a["account-email"],a["account-password"],first_name=a["account-first_name"],last_name=a.get("account-last_name","")); obj.user=u
  if commit: obj.save()
  return obj
class FacultyForm(F):
 class Meta: model=Faculty; fields=["faculty_id","department","designation"]
