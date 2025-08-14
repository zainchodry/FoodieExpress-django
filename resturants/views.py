from django.shortcuts import render, get_object_or_404
from .models import Restaurant
from django.core.paginator import Paginator




def list_restaurants(request):
    q = request.GET.get('q', '')
    restaurants = Restaurant.objects.filter(is_active=True)
    if q:
        restaurants = restaurants.filter(name__icontains=q)
    paginator = Paginator(restaurants, 6)
    page = request.GET.get('page')
    restaurants = paginator.get_page(page)
    return render(request, 'restaurant_list.html', {'restaurants': restaurants, 'q': q})



def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    return render(request, 'restaurant_detail.html', {'restaurant': restaurant})