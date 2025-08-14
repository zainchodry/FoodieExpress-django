from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from resturants.models import Restaurant
from orders.models import Order
from menu.models import MenuCategory, MenuItem
from django.db.models import Count, Sum

@login_required
def restaurant_dashboard(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    
    
    orders = Order.objects.filter(restaurant=restaurant).order_by('-created_at')
    total_orders = orders.count()
    revenue = orders.aggregate(Sum('total_price'))['total_price__sum'] or 0

    # Orders by status
    status_counts = orders.values('status').annotate(count=Count('status'))

    # Menu info
    categories = MenuCategory.objects.filter(restaurant=restaurant)
    total_items = MenuItem.objects.filter(category__restaurant=restaurant).count()

    context = {
        'restaurant': restaurant,
        'orders': orders,
        'total_orders': total_orders,
        'revenue': revenue,
        'status_counts': status_counts,
        'categories': categories,
        'total_items': total_items,
    }
    return render(request, 'dashboard.html', context)






@login_required
def dashboard_redirect(request):
    user_restaurant = request.user.restaurants.first()
    
    if user_restaurant:
        return redirect('restaurant_dashboard', restaurant_id=user_restaurant.id)
    
    return redirect('restaurant_list')