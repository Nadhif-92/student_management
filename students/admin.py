from django.contrib import admin
from .models import Student, Classroom, Attendance, Grade

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "age", "email")
    search_fields = ("name", "email")
    list_filter = ("age",)

admin.site.register(Classroom)
admin.site.register(Attendance)
admin.site.register(Grade)

