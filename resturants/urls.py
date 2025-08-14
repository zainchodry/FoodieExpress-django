from django.urls import path
from . import views

app_name = 'restaurants'



urlpatterns = [
    path('', views.list_restaurants, name='restaurant_list'),  # Fixed typo
    path('<int:pk>/', views.restaurant_detail, name='restaurant_detail'),  # Fixed typo
]