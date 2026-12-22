from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import *
from .forms import DepartmentForm,CourseForm,StudentForm,FacultyForm,AttendanceForm
def role(u):
 if u.is_superuser or u.groups.filter(name="Administration").exists(): return "Administration"
 if u.groups.filter(name="Faculty").exists(): return "Faculty"
 if u.groups.filter(name="Student").exists(): return "Student"
 return "Administration" if u.is_staff else "Student"
def login_view(request):
 if request.user.is_authenticated:return redirect("dashboard")
 err=""
 if request.method=="POST":
  u=authenticate(request,username=request.POST.get("username"),password=request.POST.get("password"))
  if u: login(request,u); return redirect("dashboard")
  err="Invalid username or password"
 return render(request,"login.html",{"error":err})
@login_required
def logout_view(request): logout(request); return redirect("login")
@login_required
def dashboard(request):
 r=role(request.user)
 if r=="Student":
  s=get_object_or_404(Student,user=request.user); a=s.attendance_set.all(); total=a.count(); present=a.filter(status="P").count()
  return render(request,"student.html",{"s":s,"records":a[:12],"total":total,"present":present,"pct":round(present*100/total,1) if total else 0})
 if r=="Faculty":
  f=get_object_or_404(Faculty,user=request.user); qs=Attendance.objects.filter(faculty=f).select_related("student","student__user")
  return render(request,"faculty.html",{"f":f,"records":qs[:10],"students":Student.objects.filter(course__department=f.department),"count":qs.count()})
 return render(request,"dashboard.html",{"stats":[("Departments",Department.objects.count()),("Courses",Course.objects.count()),("Students",Student.objects.count()),("Faculty",Faculty.objects.count()),("Attendance entries",Attendance.objects.count())],"links":[("/departments/","Departments","Manage academic units"),("/courses/","Courses","Course catalog"),("/students/","Students","Student directory"),("/faculty/","Faculty","Teaching staff"),("/attendance/","Attendance","Attendance records")],"recent":Student.objects.select_related("user","course").order_by("-joined")[:5]})
@login_required
def listing(request,kind):
 model={"departments":Department,"courses":Course,"students":Student,"faculty":Faculty,"attendance":Attendance}[kind]
 return model.objects.all()
@login_required
def departments(request): 
 if role(request.user)!="Administration":return redirect("dashboard")
 return render(request,"list.html",{"kind":"departments","title":"Departments","items":listing(request,"departments")})
@login_required
def courses(request):
 if role(request.user)!="Administration":return redirect("dashboard")
 return render(request,"list.html",{"kind":"courses","title":"Courses","items":listing(request,"courses")})
@login_required
def students(request):
 r=role(request.user); qs=Student.objects.select_related("user","course")
 if r=="Student":return redirect("dashboard")
 if r=="Faculty":qs=qs.filter(course__department=request.user.faculty.department)
 return render(request,"list.html",{"kind":"students","title":"Students","items":qs})
@login_required
def faculty(request):
 if role(request.user)!="Administration":return redirect("dashboard")
 return render(request,"list.html",{"kind":"faculty","title":"Faculty","items":listing(request,"faculty")})
@login_required
def attendance(request):
 r=role(request.user); qs=Attendance.objects.select_related("student","faculty")
 if r=="Student":return redirect("dashboard")
 if r=="Faculty":qs=qs.filter(faculty=request.user.faculty)
 return render(request,"list.html",{"kind":"attendance","title":"Attendance","items":qs})
@login_required
def add(request,kind):
 r=role(request.user)
 if kind in ["departments","courses","students","faculty"] and r!="Administration":return redirect("dashboard")
 if kind=="attendance" and r=="Student":return redirect("dashboard")
 cfg={"departments":(DepartmentForm,"Departments"),"courses":(CourseForm,"Courses"),"students":(StudentForm,"Students"),"faculty":(FacultyForm,"Faculty"),"attendance":(AttendanceForm,"Attendance")}
 formclass,title=cfg[kind]; form=formclass(request.POST or None)
 if request.method=="POST" and form.is_valid():
  obj=form.save(commit=False)
  if kind=="attendance" and r=="Faculty" and (obj.faculty_id!=request.user.faculty.id or obj.student.course.department_id!=request.user.faculty.department_id):
   messages.error(request,"Faculty can mark attendance only for their own department and faculty account.")
  else:
   obj.save(); messages.success(request,title+" saved.")
  return redirect(kind)
 return render(request,"form.html",{"form":form,"title":"Add "+title})
@login_required
def edit(request,kind,pk):
 if role(request.user)!="Administration":return redirect("dashboard")
 cfg={"departments":(Department,DepartmentForm),"courses":(Course,CourseForm),"attendance":(Attendance,AttendanceForm)}
 if kind not in cfg:return redirect("dashboard")
 model,fc=cfg[kind]; obj=get_object_or_404(model,pk=pk); form=fc(request.POST or None,instance=obj)
 if request.method=="POST" and form.is_valid():form.save();messages.success(request,"Updated.");return redirect(kind)
 return render(request,"form.html",{"form":form,"title":"Edit "+kind.title()})
@login_required
def delete(request,kind,pk):
 if role(request.user)!="Administration":return redirect("dashboard")
 model={"departments":Department,"courses":Course,"students":Student,"faculty":Faculty,"attendance":Attendance}[kind]; obj=get_object_or_404(model,pk=pk)
 if request.method=="POST":obj.delete();messages.success(request,"Deleted.");return redirect(kind)
 return render(request,"delete.html",{"obj":obj})
