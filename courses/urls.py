from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('search/', views.course_search, name='course_search'),
    path('instructor/<int:instructor_id>/', views.course_by_instructor, name='course_by_instructor'),
    path('<int:pk>/', views.course_detail, name='course_detail'),
]
