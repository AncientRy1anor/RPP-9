from django.contrib import admin
from .models import (
    Category, Dish, Ingredient, DishIngredient, Customer,
    CafeOrder, OrderItem, PreparationLog, Review
)

admin.site.register(Category)
admin.site.register(Dish)
admin.site.register(Ingredient)
admin.site.register(DishIngredient)
admin.site.register(Customer)
admin.site.register(CafeOrder)
admin.site.register(OrderItem)
admin.site.register(PreparationLog)
admin.site.register(Review)
