from django.db import models
from django.contrib.auth.models import User
class Department(models.Model):
 name=models.CharField(max_length=120,unique=True); code=models.CharField(max_length=12,unique=True)
 def __str__(self): return f"{self.code} - {self.name}"
class Course(models.Model):
 name=models.CharField(max_length=120); code=models.CharField(max_length=20,unique=True); department=models.ForeignKey(Department,on_delete=models.PROTECT); duration=models.PositiveSmallIntegerField(default=4)
 def __str__(self): return f"{self.code} - {self.name}"
class Faculty(models.Model):
 user=models.OneToOneField(User,on_delete=models.CASCADE); faculty_id=models.CharField(max_length=20,unique=True); department=models.ForeignKey(Department,on_delete=models.PROTECT); designation=models.CharField(max_length=100,default="Assistant Professor")
 def __str__(self): return self.faculty_id+" - "+self.user.get_full_name()
class Student(models.Model):
 user=models.OneToOneField(User,on_delete=models.CASCADE); enrollment=models.CharField(max_length=24,unique=True); course=models.ForeignKey(Course,on_delete=models.PROTECT); semester=models.PositiveSmallIntegerField(default=1); phone=models.CharField(max_length=15,blank=True); joined=models.DateField()
 def __str__(self): return self.enrollment+" - "+self.user.get_full_name()
class Attendance(models.Model):
 STATUS=[("P","Present"),("A","Absent")]
 student=models.ForeignKey(Student,on_delete=models.CASCADE); faculty=models.ForeignKey(Faculty,on_delete=models.PROTECT); date=models.DateField(); subject=models.CharField(max_length=100); status=models.CharField(max_length=1,choices=STATUS)
 class Meta: constraints=[models.UniqueConstraint(fields=["student","date","subject"],name="attendance_unique_day_subject")]
 def __str__(self): return f"{self.student} / {self.subject} / {self.date} / {self.get_status_display()}"
