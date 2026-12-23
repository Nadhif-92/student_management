from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Attendance, Grade, Classroom
from .forms import StudentForm
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from rest_framework import viewsets
from .serializers import StudentSerializer
from rest_framework.permissions import IsAuthenticated

def home(request):
    context = {
        "title": "Student Management System",
        "message": "Welcome to our application!",
        "name": "Ahmad"
    }

    return render(
        request,
        "students/home.html",
        context
    )

def about(request):
    context = {
        "title": "About Us",
        "description": "This application helps manage student information."
    }

    return render(
        request,
        "students/about.html",
        context
    )


@permission_required("students.view_student")
def student_list(request):
    query = request.GET.get("search", "")
    classroom_id = request.GET.get("classroom", "")

    students = Student.objects.all()

    # Search
    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query)
        )

    # Filter
    if classroom_id:
        students = students.filter(
            classroom_id=classroom_id
        )

    # Pagination
    students = students.order_by("id")

    paginator = Paginator(students, 3)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
        "classrooms": Classroom.objects.all(),
        "query": query,
        "selected_classroom": classroom_id
    }

    return render(
        request,
        "students/students.html",
        context
    )


@permission_required("students.add_student")
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )


@permission_required("students.change_student")
def student_update(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {"form": form, "student": student}
    )


@permission_required("students.delete_student")
def student_delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        student.delete()
        return redirect("student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student}
    )


def is_teacher(user):
    return (
        user.is_authenticated
        and user.groups.filter(name="Teacher").exists()
    )

@user_passes_test(is_teacher)
def teacher_dashboard(request):
    return render(request, "teacher/teacher_dashboard.html")

def dashboard(request):
    total_students = Student.objects.count()
    total_classrooms = Classroom.objects.count()
    total_attendance = Attendance.objects.count()

    average_score = Grade.objects.aggregate(
        average=Avg("score")
    )["average"] or 0

    context = {
        "total_students": total_students,
        "total_classrooms": total_classrooms,
        "total_attendance": total_attendance,
        "average_score": round(average_score, 2)
    }

    return render(
        request,
        "students/dashboard.html",
        context
    )

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    permission_classes = [IsAuthenticated]

def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    classroom = get_object_or_404(Classroom, id=student.classroom_id)
    attendance_records = Attendance.objects.filter(student=student).order_by("date")
    grades = Grade.objects.filter(student=student)
    average = Grade.objects.filter(student = student_id).aggregate(Avg("score"))["score__avg"]
    result = Grade.objects.filter(student = student_id).aggregate(average_score=Avg("score"))
    total = Attendance.objects.filter(student=student_id).count()
    present = Attendance.objects.filter(student=student_id, status="Present").count()
    percentage = (present / total * 100) if total else 0

    context = {
        "student": student,
        "classroom": classroom,
        "attendance_records": attendance_records,
        "grades": grades,
        "average": average,
        "result": result["average_score"],
        "present": present, 
        "percentage": percentage
    }

    return render(
        request,
        "students/student_detail.html",
        context
    )