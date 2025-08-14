from django.urls import path
from . import views

app_name = 'menu'  # Keep this namespace

urlpatterns = [
    path('restaurant/<int:restaurant_id>/', views.menu_list, name="menu_list"),
    path('category/add/', views.category_create, name="category_add"),
    path('item/add/', views.item_create, name="item_add"),
]