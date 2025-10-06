from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('health/', views.health, name='health'),  # for ALB health check later
]
