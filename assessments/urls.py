from django.urls import path
from . import views

urlpatterns = [
    path('', views.assessment_list, name='assessment-list'),

    path('<int:pk>/', views.assessment_detail, name='assessment-detail'),

    path('questions/', views.question_list, name='question-list'),

    path('options/', views.option_list, name='option-list'),

    path('assessment/submit/', views.submit_assessment, name='submit-assessment'),
]