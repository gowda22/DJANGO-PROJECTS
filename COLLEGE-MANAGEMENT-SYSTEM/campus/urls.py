from django.urls import path
from . import views
urlpatterns=[path("",views.dashboard,name="dashboard"),path("login/",views.login_view,name="login"),path("logout/",views.logout_view,name="logout"),
 path("departments/",views.departments,name="departments"),path("courses/",views.courses,name="courses"),path("students/",views.students,name="students"),path("faculty/",views.faculty,name="faculty"),path("attendance/",views.attendance,name="attendance"),
 path("add/<str:kind>/",views.add,name="add"),path("edit/<str:kind>/<int:pk>/",views.edit,name="edit"),path("delete/<str:kind>/<int:pk>/",views.delete,name="delete")]
