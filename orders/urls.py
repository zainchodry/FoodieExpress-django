from django.urls import path
from . import views

app_name = 'orders'  # Add this namespace

urlpatterns = [
    path('cart/', views.cart, name='cart'),
    path('add/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/<int:restaurant_id>/', views.checkout, name='checkout'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),
    path('', views.order_list, name='order_list'),
]