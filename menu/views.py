from django.shortcuts import render, get_object_or_404, redirect
from .models import MenuCategory, MenuItem
from resturants.models import Restaurant
from .forms import MenuCategoryForm, MenuItemForm




def menu_list(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    categories = restaurant.categories.all()
    return render(request, "menu_list.html", {
        "restaurant": restaurant,
        "categories": categories,
        "restaurant_id": restaurant_id  # Pass this to template
    })

def category_create(request, restaurant_id=None):  # Add restaurant_id parameter
    if request.method == "POST":
        form = MenuCategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            if restaurant_id:
                category.restaurant = get_object_or_404(Restaurant, id=restaurant_id)
            category.save()
            return redirect('menu:menu_list', restaurant_id=restaurant_id)
    else:
        form = MenuCategoryForm()
    return render(request, "category_form.html", {"form": form})





def item_create(request):
    if request.method == "POST":
        form = MenuItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("restaurant_list")
    else:
        form = MenuItemForm()
    return render(request, "item_form.html", {"form": form})