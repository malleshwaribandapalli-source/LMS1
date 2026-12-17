from django.contrib import admin
from .models import Recommendation


@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'course', 'score', 'created_at')
    search_fields = ('student__name', 'course__title')
    list_filter = ('created_at',)