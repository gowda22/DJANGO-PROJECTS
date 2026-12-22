from django.core.management.base import BaseCommand
from django.contrib.auth.models import User,Group
from django.utils import timezone
from campus.models import Department,Course,Faculty,Student
class Command(BaseCommand):
 help="Create demo departments, role accounts and fictional students."
 def handle(self,*args,**kwargs):
  groups={n:Group.objects.get_or_create(name=n)[0] for n in ["Administration","Faculty","Student"]}
  deps={}
  for name,code in [("Information Science and Engineering","ISE"),("Computer Science and Engineering","CSE"),("Electronics and Communication Engineering","ECE"),("Mechanical Engineering","ME")]:
   deps[code]=Department.objects.get_or_create(code=code,defaults={"name":name})[0]
  courses={}
  for code,dep in [("BE-ISE","ISE"),("BE-CSE","CSE"),("BE-ECE","ECE"),("BE-ME","ME")]:
   courses[code]=Course.objects.get_or_create(code=code,defaults={"name":"Bachelor of Engineering - "+dep,"department":deps[dep],"duration":4})[0]
  def account(username,first,last,email,group):
   u,created=User.objects.get_or_create(username=username,defaults={"first_name":first,"last_name":last,"email":email})
   if created:u.set_password("Campus@123");u.save()
   u.groups.add(groups[group]);return u
  account("admin.demo","Campus","Administrator","admin@example.com","Administration")
  fu=account("faculty.ise","Ravi","Kumar","faculty@example.com","Faculty")
  Faculty.objects.get_or_create(user=fu,defaults={"faculty_id":"FAC-ISE-001","department":deps["ISE"],"designation":"Assistant Professor"})
  data=[("student.ise","Aarav","Sharma","STU-ISE-001","BE-ISE",5),("student.ise2","Ananya","Rao","STU-ISE-002","BE-ISE",5),("student.cse","Kiran","Patil","STU-CSE-001","BE-CSE",3),("student.ece","Meera","Nair","STU-ECE-001","BE-ECE",4),("student.me","Arjun","Das","STU-ME-001","BE-ME",6)]
  for uname,first,last,enroll,course,sem in data:
   u=account(uname,first,last,uname+"@demo.local","Student")
   Student.objects.get_or_create(user=u,defaults={"enrollment":enroll,"course":courses[course],"semester":sem,"phone":"9000000000","joined":timezone.localdate()})
  self.stdout.write(self.style.SUCCESS("Demo data created. Password for demo accounts: Campus@123"))
