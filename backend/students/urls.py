from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_login, name='student_login'),
    path('login/', views.student_login, name='login'),
    path('register/', views.student_register, name='register'),
    path('logout/', views.student_logout, name='logout'),
    path('dashboard/', views.student_dashboard, name='dashboard'),
    path('exam/<int:exam_id>/start/', views.start_exam, name='start_exam'),
    path('exam/<int:attempt_id>/', views.exam_page, name='exam_page'),
    path('exam/<int:attempt_id>/submit/', views.submit_exam, name='submit_exam'),
    path('exam/<int:attempt_id>/result/', views.exam_result, name='exam_result'),
]
