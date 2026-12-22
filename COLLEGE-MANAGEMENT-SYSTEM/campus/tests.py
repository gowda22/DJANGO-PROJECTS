from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse

@override_settings(ALLOWED_HOSTS=["testserver", "localhost"])
class CampusSmokeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", verbosity=0)

    def test_anonymous_redirect(self):
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 302)

    def test_role_dashboards(self):
        for username in ("admin.demo", "faculty.ise", "student.ise"):
            with self.subTest(username=username):
                self.client.force_login(User.objects.get(username=username))
                self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)

    def test_student_cannot_access_administration(self):
        self.client.force_login(User.objects.get(username="student.ise"))
        self.assertRedirects(self.client.get(reverse("departments")), reverse("dashboard"))
