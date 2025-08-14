from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from menu.models import MenuItem
from .models import Order, OrderItem
from resturants.models import Restaurant
from django.contrib import messages



@login_required
def cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for item_id, quantity in cart.items():
        menu_item = get_object_or_404(MenuItem, id=item_id)
        items.append({
            'menu_item': menu_item,
            'quantity': quantity,
            'total': menu_item.price * quantity
        })
        total += menu_item.price * quantity
    return render(request, 'cart.html', {'items': items, 'total': total})



@login_required
def add_to_cart(request, item_id):
    menu_item = get_object_or_404(MenuItem, id=item_id)
    
    if not menu_item.is_available:
        messages.error(request, "This item is currently unavailable")
        return redirect('menu:menu_list', restaurant_id=menu_item.category.restaurant.id)
    
    if request.method == 'POST':
        try:
            quantity = int(request.POST.get('quantity', 1))
            if quantity < 1:
                raise ValueError
        except (ValueError, TypeError):
            messages.error(request, "Please enter a valid quantity")
            return redirect('menu:menu_list', restaurant_id=menu_item.category.restaurant.id)
        
        cart = request.session.get('cart', {})
        current_quantity = cart.get(str(item_id), 0)
        cart[str(item_id)] = current_quantity + quantity
        request.session['cart'] = cart
        request.session.modified = True
        
        messages.success(request, f"Added {quantity} x {menu_item.name} to your cart")
        
        # Redirect back to the menu page
        return redirect('menu:menu_list', restaurant_id=menu_item.category.restaurant.id)
    
    return redirect('menu:menu_list', restaurant_id=menu_item.category.restaurant.id)
@login_required
def remove_from_cart(request, item_id):
    cart = request.session.get('cart', {})
    if str(item_id) in cart:
        menu_item = get_object_or_404(MenuItem, id=item_id)
        messages.success(request, f"Removed {menu_item.name} from your cart")
        del cart[str(item_id)]
        request.session['cart'] = cart
        request.session.modified = True
    return redirect('orders:cart')


@login_required
def checkout(request, restaurant_id):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('menu:menu_list', restaurant_id=restaurant_id)

    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    order = Order.objects.create(user=request.user, restaurant=restaurant)

    total = 0
    for item_id, quantity in cart.items():
        menu_item = get_object_or_404(MenuItem, id=item_id)
        order_item = OrderItem.objects.create(
            order=order,
            menu_item=menu_item,
            quantity=quantity,
            price=menu_item.price * quantity
        )
        total += order_item.price

    order.total_price = total
    order.save()
    request.session['cart'] = {}  # clear cart after checkout
    
    # Add the namespace 'orders:' before the URL name
    return redirect('orders:order_detail', order_id=order.id)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'order_detail.html', {'order': order})



@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'order_list.html', {'orders': orders})