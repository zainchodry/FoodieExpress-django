from django.contrib import admin
from .models import Restaurant




@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'owner', 'is_active')
    search_fields = ('name', 'owner__username')

    