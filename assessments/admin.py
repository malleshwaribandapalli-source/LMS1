from django.contrib import admin
from .models import Assessment, Question, Option


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'course', 'total_marks', 'passing_marks', 'is_active')
    search_fields = ('title',)
    list_filter = ('is_active',)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('id', 'assessment', 'question_type', 'marks')
    search_fields = ('question_text',)


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'question', 'option_text', 'is_correct')
    list_filter = ('is_correct',)