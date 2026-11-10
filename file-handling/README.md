# File Handling — Django Student Assignment Portal

A beginner-friendly Django project based on the provided class reference images. It demonstrates file uploads, model fields, `ModelForm`, field-level validation, `request.FILES`, file storage using `MEDIA_ROOT`, listing submissions, and opening/downloading an uploaded file. It also includes responsive CSS.

## Project layout

```text
file-handling/
├── manage.py
├── requirements.txt
├── README.md
├── assignment_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── assignments/
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    ├── static/assignments/css/style.css
    └── templates/assignments/
        ├── base.html
        ├── list.html
        └── upload.html
```

## Setup on Windows PowerShell

Open PowerShell and navigate to the extracted project root — the folder that contains `manage.py`.

```powershell
cd path\to\file-handling
py -m venv env
.\env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open these pages in the browser:

- `http://127.0.0.1:8000/` — redirects to the submissions list
- `http://127.0.0.1:8000/assignments/` — list uploaded submissions
- `http://127.0.0.1:8000/assignments/upload/` — upload a file
- `http://127.0.0.1:8000/admin/` — Django admin (run `python manage.py createsuperuser` first)

If PowerShell blocks activation, try this only for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\env\Scripts\Activate.ps1
```

## How file upload works

1. The model defines `assignment_file = models.FileField(upload_to="assignments/")`.
2. The form is a `ModelForm`; it includes the model's student name, course, and file fields.
3. `clean_student_name()`, `clean_course()`, and `clean_assignment_file()` demonstrate field-level validation.
4. The HTML form uses `method="post"`, `enctype="multipart/form-data"`, and `{% csrf_token %}`.
5. The view binds both `request.POST` and `request.FILES`, checks `form.is_valid()`, then calls `form.save()`.
6. `MEDIA_ROOT` points to the local `media/` folder. `upload_to="assignments/"` puts uploaded files in `media/assignments/`.
7. The list template renders each saved record and uses `assignment.assignment_file.url` to open the file.

## Allowed upload types and size

For this learning example, the form accepts `.pdf`, `.png`, `.jpg`, `.jpeg`, `.doc`, `.docx`, `.txt`, and `.zip`, up to 10 MB. This extension/size check is useful for learning validation but is not complete file security or malware scanning. For a real public website, add stronger content verification, access controls, storage protection, and production upload-serving configuration. The development `static()` media URL helper is only for local development.

## Common commands

Run from the directory containing `manage.py`:

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
python manage.py test
```

- `makemigrations`: creates migration files from model changes.
- `migrate`: applies migrations to the database.
- `runserver`: starts Django's local development server.
- `test`: runs the included basic tests.

## Common errors

- **Can't open `manage.py`:** PowerShell is in the wrong folder. Run `dir` and navigate to the folder where `manage.py` is listed.
- **404 at `/`:** this project redirects `/` to `/assignments/`; confirm the server is running and that you're using this project's `assignment_project/urls.py`.
- **No such table:** run `makemigrations` and `migrate` from the project root.
- **File not received:** confirm `enctype="multipart/form-data"` is on the HTML form and the view uses `AssignmentForm(request.POST, request.FILES)`.
- **CSS not appearing:** check that the app's `static/assignments/css/style.css` path is exact and restart/reload the development server/browser.
