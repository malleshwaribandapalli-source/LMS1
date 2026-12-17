from django.urls import path
from . import views

urlpatterns = [
    path('', views.recommendation_list, name='recommendation-list'),
    path('<int:pk>/', views.recommendation_detail, name='recommendation-detail'),

    path(
        'personalized/<int:student_id>/',
        views.personalized_recommendations,
        name='personalized-recommendations'
    ),
]