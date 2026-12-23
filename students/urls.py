from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet

"""urlpatterns = [
    path("", views.student_list, name="student_list"),
    path("add/", views.student_create, name="student_create"),
    path(
        "<int:student_id>/edit/",
        views.student_update,
        name="student_update"
    ),
    path(
        "<int:student_id>/delete/",
        views.student_delete,
        name="student_delete"
    ),
    path(
        "teacher/",
        views.teacher_dashboard,
        name="teacher_dashboard"
    ),
    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),
    path(
        "<int:student_id>/detail/",
        views.student_detail,
        name="student_detail"
    )
]"""

router = DefaultRouter()
router.register(r"students", StudentViewSet)

urlpatterns = [
    path("", include(router.urls)),
]