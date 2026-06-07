from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Dish

class DishListView(ListView):
    model = Dish
    template_name = "dishes/dish_list.html"

class DishDetailView(DetailView):
    model = Dish
    template_name = "dishes/dish_detail.html"

class DishCreateView(CreateView):
    model = Dish
    fields = ["name", "category", "price"]
    template_name = "dishes/dish_form.html"
    success_url = reverse_lazy("dish_list")

class DishUpdateView(UpdateView):
    model = Dish
    fields = ["name", "category", "price"]
    template_name = "dishes/dish_form.html"
    success_url = reverse_lazy("dish_list")

class DishDeleteView(DeleteView):
    model = Dish
    template_name = "dishes/dish_confirm_delete.html"
    success_url = reverse_lazy("dish_list")