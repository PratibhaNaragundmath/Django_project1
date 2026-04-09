from django.urls import path
from . import views

urlpatterns = [
    
    path('login/', views.login_view, name='login_view'),
    path('register/', views.student_register, name='register'),
    path('logout/', views.student_logout, name='student_logout'),
    
    path('', views.student_list, name='student_list'),
    path('add/', views.add_student, name='add_student'),
    path('update/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    
    path('add1/', views.add_student1, name='add_student1'),
    path('update1/<int:id>/', views.update_student1, name='update_student1'),
]