from django.urls import path
from . import views

urlpatterns = [
    path('employess/', views.employee_list, name='employee_list'),

    path('employess/<int:pk>/', views.employee_detail, name='employee_detail'),
]