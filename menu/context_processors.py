from resturants.models import Restaurant

def restaurant_context(request):
    context = {}
    if request.user.is_authenticated:
        try:
            restaurant = request.user.restaurants.first()  # Using your ForeignKey relation
            if restaurant:
                context['restaurant_id'] = restaurant.id
        except AttributeError:
            pass
    return context