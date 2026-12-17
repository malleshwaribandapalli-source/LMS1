
from django.contrib import admin
from .models import Student, Course, Enrollment


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'roll_number', 'department', 'year')
    search_fields = ('name', 'email', 'roll_number')
    list_filter = ('department', 'year')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'instructor', 'duration')
    search_fields = ('title', 'category', 'instructor')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'course', 'enrolled_at', 'progress', 'is_completed')
    list_filter = ('is_completed', 'enrolled_at')
    search_fields = ('student__name', 'course__title')
