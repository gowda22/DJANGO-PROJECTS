from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .decorators import staff_required
from .forms import CourseForm, EnrollmentForm, StudentForm
from .models import Course, Enrollment, Student


@login_required
def dashboard(request):
    context = {
        "course_count": Course.objects.count(),
        "student_count": Student.objects.count(),
        "enrollment_count": Enrollment.objects.count(),
        "recent_enrollments": Enrollment.objects.select_related("student", "course").order_by("-id")[:5],
    }
    return render(request, "dashboard.html", context)


# -------------------- COURSES --------------------
@login_required
def course_list(request):
    courses = Course.objects.all().order_by("name")
    return render(request, "courses/course_list.html", {"courses": courses})


@staff_required
def course_add(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course added successfully.")
            return redirect("course_list")
    else:
        form = CourseForm()
    return render(request, "courses/course_form.html", {"form": form, "page_title": "Add Course"})


@staff_required
def course_edit(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully.")
            return redirect("course_list")
    else:
        form = CourseForm(instance=course)
    return render(request, "courses/course_form.html", {"form": form, "page_title": "Edit Course"})


@staff_required
def course_delete(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == "POST":
        try:
            course.delete()
            messages.success(request, "Course deleted successfully.")
        except ProtectedError:
            messages.error(request, "This course is used by an enrollment and cannot be deleted.")
        return redirect("course_list")
    return render(request, "courses/course_confirm_delete.html", {"course": course})


# -------------------- STUDENTS --------------------
@login_required
def student_list(request):
    students = Student.objects.all().order_by("full_name")
    return render(request, "students/student_list.html", {"students": students})


@staff_required
def student_add(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {"form": form, "page_title": "Add Student"})


@staff_required
def student_edit(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully.")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "students/student_form.html", {"form": form, "page_title": "Edit Student"})


@staff_required
def student_delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {"student": student})


# -------------------- ENROLLMENTS --------------------
@login_required
def enrollment_list(request):
    enrollments = Enrollment.objects.select_related("student", "course").order_by("-enrollment_date")
    return render(request, "enrollments/enrollment_list.html", {"enrollments": enrollments})


@staff_required
def enrollment_add(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student enrolled successfully.")
            return redirect("enrollment_list")
    else:
        form = EnrollmentForm()
    return render(request, "enrollments/enrollment_form.html", {"form": form, "page_title": "Add Enrollment"})


@staff_required
def enrollment_edit(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    if request.method == "POST":
        form = EnrollmentForm(request.POST, instance=enrollment)
        if form.is_valid():
            form.save()
            messages.success(request, "Enrollment updated successfully.")
            return redirect("enrollment_list")
    else:
        form = EnrollmentForm(instance=enrollment)
    return render(request, "enrollments/enrollment_form.html", {"form": form, "page_title": "Edit Enrollment"})


@staff_required
def enrollment_delete(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    if request.method == "POST":
        enrollment.delete()
        messages.success(request, "Enrollment deleted successfully.")
        return redirect("enrollment_list")
    return render(request, "enrollments/enrollment_confirm_delete.html", {"enrollment": enrollment})
