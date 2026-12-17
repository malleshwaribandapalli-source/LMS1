from django.urls import path
from . import views

urlpatterns = [
    path('', views.learning_home, name='learning-home'),
    path('content/', views.learning_content_list, name='learning-content-list'),
    path('progress/<int:pk>/', views.learning_progress, name='learning-progress'),
    path('dashboard/', views.learning_dashboard, name='learning-dashboard'),
]