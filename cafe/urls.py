from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dish
    path('dishes/', views.DishListView.as_view(), name='dish_list'),
    path('dishes/<int:pk>/', views.DishDetailView.as_view(), name='dish_detail'),
    path('dishes/create/', views.DishCreateView.as_view(), name='dish_create'),
    path('dishes/<int:pk>/edit/', views.DishUpdateView.as_view(), name='dish_update'),
    path('dishes/<int:pk>/delete/', views.DishDeleteView.as_view(), name='dish_delete'),

    # Category
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('categories/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('categories/<int:pk>/edit/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('categories/<int:pk>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),

    # Ingredient
    path('ingredients/', views.IngredientListView.as_view(), name='ingredient_list'),
    path('ingredients/create/', views.IngredientCreateView.as_view(), name='ingredient_create'),
    path('ingredients/<int:pk>/edit/', views.IngredientUpdateView.as_view(), name='ingredient_update'),
    path('ingredients/<int:pk>/delete/', views.IngredientDeleteView.as_view(), name='ingredient_delete'),

    # DishIngredient
    path('dish-ingredients/', views.DishIngredientListView.as_view(), name='dishingredient_list'),
    path('dish-ingredients/create/', views.DishIngredientCreateView.as_view(), name='dishingredient_create'),
    path('dish-ingredients/<int:pk>/edit/', views.DishIngredientUpdateView.as_view(), name='dishingredient_update'),
    path('dish-ingredients/<int:pk>/delete/', views.DishIngredientDeleteView.as_view(), name='dishingredient_delete'),

    # Customer
    path('customers/', views.CustomerListView.as_view(), name='customer_list'),
    path('customers/create/', views.CustomerCreateView.as_view(), name='customer_create'),
    path('customers/<int:pk>/edit/', views.CustomerUpdateView.as_view(), name='customer_update'),
    path('customers/<int:pk>/delete/', views.CustomerDeleteView.as_view(), name='customer_delete'),

    # CafeOrder
    path('orders/', views.CafeOrderListView.as_view(), name='cafeorder_list'),
    path('orders/create/', views.CafeOrderCreateView.as_view(), name='cafeorder_create'),
    path('orders/<int:pk>/edit/', views.CafeOrderUpdateView.as_view(), name='cafeorder_update'),
    path('orders/<int:pk>/delete/', views.CafeOrderDeleteView.as_view(), name='cafeorder_delete'),

    # OrderItem
    path('order-items/', views.OrderItemListView.as_view(), name='orderitem_list'),
    path('order-items/create/', views.OrderItemCreateView.as_view(), name='orderitem_create'),
    path('order-items/<int:pk>/edit/', views.OrderItemUpdateView.as_view(), name='orderitem_update'),
    path('order-items/<int:pk>/delete/', views.OrderItemDeleteView.as_view(), name='orderitem_delete'),

    # PreparationLog
    path('preparation/', views.PreparationLogListView.as_view(), name='preparationlog_list'),
    path('preparation/create/', views.PreparationLogCreateView.as_view(), name='preparationlog_create'),
    path('preparation/<int:pk>/edit/', views.PreparationLogUpdateView.as_view(), name='preparationlog_update'),
    path('preparation/<int:pk>/delete/', views.PreparationLogDeleteView.as_view(), name='preparationlog_delete'),

    # Review
    path('reviews/', views.ReviewListView.as_view(), name='review_list'),
    path('reviews/create/', views.ReviewCreateView.as_view(), name='review_create'),
    path('reviews/<int:pk>/edit/', views.ReviewUpdateView.as_view(), name='review_update'),
    path('reviews/<int:pk>/delete/', views.ReviewDeleteView.as_view(), name='review_delete'),
]
