from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('departments',views.departments),
    path('courses', views.courses),
    path('faculty', views.faculty),
    path('students.csv', views.students)
]