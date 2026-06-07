from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages

from .models import (
    Dish, Category, Ingredient, DishIngredient,
    Customer, CafeOrder, OrderItem, PreparationLog, Review
)


# ── Вспомогательные миксины ──────────────────────────────────────────────────

class ManagerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Только менеджеры (группа 'manager') или суперпользователи."""
    def test_func(self):
        return self.request.user.is_superuser or \
               self.request.user.groups.filter(name='manager').exists()


class CookRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Повара (группа 'cook') или менеджеры/суперпользователи."""
    def test_func(self):
        return self.request.user.is_superuser or \
               self.request.user.groups.filter(name__in=['manager', 'cook']).exists()


# ── Аутентификация ───────────────────────────────────────────────────────────

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('dish_list')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dish_list')
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


# ── Dish ─────────────────────────────────────────────────────────────────────

class DishListView(LoginRequiredMixin, ListView):
    model = Dish
    template_name = "dishes/dish_list.html"

class DishDetailView(LoginRequiredMixin, DetailView):
    model = Dish
    template_name = "dishes/dish_detail.html"

class DishCreateView(ManagerRequiredMixin, CreateView):
    model = Dish
    fields = ["name", "category", "price"]
    template_name = "dishes/dish_form.html"
    success_url = reverse_lazy("dish_list")

class DishUpdateView(ManagerRequiredMixin, UpdateView):
    model = Dish
    fields = ["name", "category", "price"]
    template_name = "dishes/dish_form.html"
    success_url = reverse_lazy("dish_list")

class DishDeleteView(ManagerRequiredMixin, DeleteView):
    model = Dish
    template_name = "dishes/dish_confirm_delete.html"
    success_url = reverse_lazy("dish_list")


# ── Category ─────────────────────────────────────────────────────────────────

class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = "category/category_list.html"

class CategoryCreateView(ManagerRequiredMixin, CreateView):
    model = Category
    fields = ["name"]
    template_name = "category/category_form.html"
    success_url = reverse_lazy("category_list")

class CategoryUpdateView(ManagerRequiredMixin, UpdateView):
    model = Category
    fields = ["name"]
    template_name = "category/category_form.html"
    success_url = reverse_lazy("category_list")

class CategoryDeleteView(ManagerRequiredMixin, DeleteView):
    model = Category
    template_name = "category/category_confirm_delete.html"
    success_url = reverse_lazy("category_list")


# ── Ingredient ───────────────────────────────────────────────────────────────

class IngredientListView(LoginRequiredMixin, ListView):
    model = Ingredient
    template_name = "ingredient/ingredient_list.html"

class IngredientCreateView(ManagerRequiredMixin, CreateView):
    model = Ingredient
    fields = ["name"]
    template_name = "ingredient/ingredient_form.html"
    success_url = reverse_lazy("ingredient_list")

class IngredientUpdateView(ManagerRequiredMixin, UpdateView):
    model = Ingredient
    fields = ["name"]
    template_name = "ingredient/ingredient_form.html"
    success_url = reverse_lazy("ingredient_list")

class IngredientDeleteView(ManagerRequiredMixin, DeleteView):
    model = Ingredient
    template_name = "ingredient/ingredient_confirm_delete.html"
    success_url = reverse_lazy("ingredient_list")


# ── DishIngredient ────────────────────────────────────────────────────────────

class DishIngredientListView(LoginRequiredMixin, ListView):
    model = DishIngredient
    template_name = "dishingredient/dishingredient_list.html"

class DishIngredientCreateView(ManagerRequiredMixin, CreateView):
    model = DishIngredient
    fields = ["dish", "ingredient", "amount_grams"]
    template_name = "dishingredient/dishingredient_form.html"
    success_url = reverse_lazy("dishingredient_list")

class DishIngredientUpdateView(ManagerRequiredMixin, UpdateView):
    model = DishIngredient
    fields = ["dish", "ingredient", "amount_grams"]
    template_name = "dishingredient/dishingredient_form.html"
    success_url = reverse_lazy("dishingredient_list")

class DishIngredientDeleteView(ManagerRequiredMixin, DeleteView):
    model = DishIngredient
    template_name = "dishingredient/dishingredient_confirm_delete.html"
    success_url = reverse_lazy("dishingredient_list")


# ── Customer ─────────────────────────────────────────────────────────────────

class CustomerListView(ManagerRequiredMixin, ListView):
    model = Customer
    template_name = "customer/customer_list.html"

class CustomerCreateView(ManagerRequiredMixin, CreateView):
    model = Customer
    fields = ["full_name", "email"]
    template_name = "customer/customer_form.html"
    success_url = reverse_lazy("customer_list")

class CustomerUpdateView(ManagerRequiredMixin, UpdateView):
    model = Customer
    fields = ["full_name", "email"]
    template_name = "customer/customer_form.html"
    success_url = reverse_lazy("customer_list")

class CustomerDeleteView(ManagerRequiredMixin, DeleteView):
    model = Customer
    template_name = "customer/customer_confirm_delete.html"
    success_url = reverse_lazy("customer_list")


# ── CafeOrder ────────────────────────────────────────────────────────────────

class CafeOrderListView(CookRequiredMixin, ListView):
    model = CafeOrder
    template_name = "cafeorder/cafeorder_list.html"

class CafeOrderCreateView(ManagerRequiredMixin, CreateView):
    model = CafeOrder
    fields = ["customer", "status"]
    template_name = "cafeorder/cafeorder_form.html"
    success_url = reverse_lazy("cafeorder_list")

class CafeOrderUpdateView(CookRequiredMixin, UpdateView):
    model = CafeOrder
    fields = ["customer", "status"]
    template_name = "cafeorder/cafeorder_form.html"
    success_url = reverse_lazy("cafeorder_list")

class CafeOrderDeleteView(ManagerRequiredMixin, DeleteView):
    model = CafeOrder
    template_name = "cafeorder/cafeorder_confirm_delete.html"
    success_url = reverse_lazy("cafeorder_list")


# ── OrderItem ────────────────────────────────────────────────────────────────

class OrderItemListView(CookRequiredMixin, ListView):
    model = OrderItem
    template_name = "orderitem/orderitem_list.html"

class OrderItemCreateView(ManagerRequiredMixin, CreateView):
    model = OrderItem
    fields = ["order", "dish", "quantity"]
    template_name = "orderitem/orderitem_form.html"
    success_url = reverse_lazy("orderitem_list")

class OrderItemUpdateView(ManagerRequiredMixin, UpdateView):
    model = OrderItem
    fields = ["order", "dish", "quantity"]
    template_name = "orderitem/orderitem_form.html"
    success_url = reverse_lazy("orderitem_list")

class OrderItemDeleteView(ManagerRequiredMixin, DeleteView):
    model = OrderItem
    template_name = "orderitem/orderitem_confirm_delete.html"
    success_url = reverse_lazy("orderitem_list")


# ── PreparationLog ───────────────────────────────────────────────────────────

class PreparationLogListView(CookRequiredMixin, ListView):
    model = PreparationLog
    template_name = "preparationlog/preparationlog_list.html"

class PreparationLogCreateView(CookRequiredMixin, CreateView):
    model = PreparationLog
    fields = ["order_item", "started_at", "finished_at"]
    template_name = "preparationlog/preparationlog_form.html"
    success_url = reverse_lazy("preparationlog_list")

class PreparationLogUpdateView(CookRequiredMixin, UpdateView):
    model = PreparationLog
    fields = ["order_item", "started_at", "finished_at"]
    template_name = "preparationlog/preparationlog_form.html"
    success_url = reverse_lazy("preparationlog_list")

class PreparationLogDeleteView(CookRequiredMixin, DeleteView):
    model = PreparationLog
    template_name = "preparationlog/preparationlog_confirm_delete.html"
    success_url = reverse_lazy("preparationlog_list")


# ── Review ───────────────────────────────────────────────────────────────────

class ReviewListView(CookRequiredMixin, ListView):
    model = Review
    template_name = "review/review_list.html"

class ReviewCreateView(CookRequiredMixin, CreateView):
    model = Review
    fields = ["order_item", "rating", "text"]
    template_name = "review/review_form.html"
    success_url = reverse_lazy("review_list")

class ReviewUpdateView(CookRequiredMixin, UpdateView):
    model = Review
    fields = ["order_item", "rating", "text"]
    template_name = "review/review_form.html"
    success_url = reverse_lazy("review_list")

class ReviewDeleteView(ManagerRequiredMixin, DeleteView):
    model = Review
    template_name = "review/review_confirm_delete.html"
    success_url = reverse_lazy("review_list")
