# Student Feedback Form Validation

Feedback records with name, email and message, Django form handling and feedback display.

## Local setup

Open `feedback_project/`, which contains `manage.py`. Create a compatible Python virtual environment, install Django (use the version indicated in the project's generated settings/migrations), run `python manage.py check`, `python manage.py migrate`, then `python manage.py runserver`. Use `createsuperuser` if you need the admin interface.

Classroom project only: use a fresh local demo database and configure production secrets and access controls before deployment. No hosted demo or fresh runtime test was established for this mini-project.
