from django.urls import path
from . import views





urlpatterns = [
    path('restaurant/<int:restaurant_id>/', views.restaurant_dashboard, name='restaurant_dashboard'),
    path('dashboard', views.dashboard_redirect, name = 'restaurant_list')
]
