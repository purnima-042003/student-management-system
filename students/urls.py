from django.urls import path
from . import views

urlpatterns = [
     path('', views.dashboard, name='dashboard'),
     path('add/',views.add_student, name='add_student'),
     path('courses/', views.view_courses, name='view_courses'),
     path('courses/add/', views.add_course, name='add_course'),
     path('courses/edit/<int:id>/', views.edit_course, name='edit_course'),
     path('courses/delete/<int:id>/', views.delete_course, name='delete_course'),
]