# Coaching Center Management System

A beginner-friendly Django project for managing courses, students and enrollments. It uses one Django app (`academy`), SQLite, Django ModelForms, basic field validation, CRUD views, login and staff-only write access. CSS is kept in one small external stylesheet.

## 1. Project features

- Dashboard showing course, student and enrollment counts.
- Add, display, update and delete courses.
- Add, display, update and delete students.
- Enroll a student in a course and update enrollment status.
- Course, student and enrollment forms using `ModelForm`.
- Field validation for course name, student name and phone number.
- Django built-in login and logout.
- Authentication: all application pages require login.
- Authorization: logged-in staff users can add, edit and delete; other logged-in users can view records only.
- Django admin for managing records.
- Simple external CSS at `static/css/style.css`.

## 2. Folder structure

```text
Coaching-Center-Management-System/
│   manage.py
│   requirements.txt
│   README.md
│
├── coaching_center/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── academy/
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── decorators.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── registration/login.html
│   ├── courses/
│   ├── students/
│   └── enrollments/
│
└── static/
    └── css/style.css
```

## 3. Run on Windows PowerShell

Open the extracted **project root folder**, the folder that contains `manage.py`, in VS Code. Run one command at a time:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell blocks activation, run this once in that terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Use `python` after activating `.venv`, so commands use the virtual environment's Python installation.

## 4. Open these pages

- Login: http://127.0.0.1:8000/accounts/login/
- Dashboard: http://127.0.0.1:8000/
- Courses: http://127.0.0.1:8000/courses/
- Students: http://127.0.0.1:8000/students/
- Enrollments: http://127.0.0.1:8000/enrollments/
- Admin: http://127.0.0.1:8000/admin/

Create the first account using `createsuperuser`. A superuser is also a staff user, so it can add, edit and delete records. You can create other users in Django admin; tick **Staff status** for accounts that should manage records.

## 5. Understand the three models

- `Course`: course name, duration, fees and description.
- `Student`: student name, email, phone, address and joined date.
- `Enrollment`: connects one student to one course using two `ForeignKey` fields, with enrollment date and status.

`on_delete=models.CASCADE` means deleting a student also deletes their enrollment records. `on_delete=models.PROTECT` prevents deleting a course while enrollments refer to it.

## 6. Important Django concepts used

- `models.Model`: defines database tables.
- `CharField`, `EmailField`, `DecimalField`, `DateField`, `TextField`: database fields.
- `ForeignKey`: connects enrollment to student and course.
- `ModelForm`: builds forms from model fields.
- `clean_full_name()`, `clean_phone()`, `clean_name()`: custom field-level validation.
- `request.method == "POST"`: handles form submission.
- `form.is_valid()` and `form.save()`: validate and save data.
- `render()`: returns an HTML page.
- `redirect()`: sends the browser to another URL after successful saving.
- `get_object_or_404()`: fetches a record or returns a 404 response.
- `login_required`: requires the user to log in.
- `staff_required`: allows only logged-in staff to change records.
- `{% csrf_token %}`: protects POST forms against CSRF.
- `messages`: displays success and error messages.

## 7. Learning order

1. Read `academy/models.py` and understand the three tables.
2. Read `academy/forms.py` and follow the validation methods.
3. Read one create view in `academy/views.py` from top to bottom.
4. Compare create and edit views; notice `instance=object` in edit forms.
5. Read `academy/urls.py` and match each URL to its view.
6. Read one list template and understand `{% for %}`.
7. Read `academy/decorators.py` to understand staff-only authorization.
8. Open `static/css/style.css` and change one or two simple properties to practise external CSS.

This is a local learning project, not production-ready software. Before real deployment, replace the development secret key, configure `DEBUG` and `ALLOWED_HOSTS`, use a production database and web server, and review security and access rules.
