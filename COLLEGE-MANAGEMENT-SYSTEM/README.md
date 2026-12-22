# CampusSphere College Management System (Django)

A learning/demo project organized around **three application roles**: Administration, Faculty, and Student. Includes login/logout, role-specific dashboards, department/course/student/faculty directories, attendance entry and student attendance summary, responsive CSS, and Django Admin.

## Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations campus
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```
Open `http://127.0.0.1:8000/`. Django Admin is `http://127.0.0.1:8000/admin/`.

## Demo accounts (fictional)
Password for all demo accounts: `Campus@123`
- Administration: `admin.demo`
- Faculty: `faculty.ise`
- Student: `student.ise` (also student.ise2, student.cse, student.ece, student.me)

Use `createsuperuser` to create a separate Django superuser for `/admin/`. Demo administration account is a normal application user, not a Django superuser.

## Departments included
ISE, CSE, ECE, Mechanical Engineering. Demo student records are fictional. `seed_demo` is safe to run again; it creates missing demo records.

## Role access
- Administration: college-wide dashboard and CRUD for academic records.
- Faculty: department student list and attendance management.
- Student: own dashboard and attendance summary.
- Django Admin: separate technical backend available to Django superusers.

Educational local demo only. Before deployment, configure a production secret, `DEBUG=False`, secure hosting, password reset, privacy, and audit/security policies.
