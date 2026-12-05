from django.contrib import admin
from .models import Customer, Restaurant, FoodItem, Order

admin.site.register(Customer)
admin.site.register(Restaurant)
admin.site.register(FoodItem)
admin.site.register(Order)
