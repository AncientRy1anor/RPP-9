from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Dish(models.Model):
    name = models.CharField(max_length=150, unique=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="dishes")
    price = models.DecimalField(max_digits=8, decimal_places=2)
    ingredients = models.ManyToManyField("Ingredient", through="DishIngredient", related_name="dishes")

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.name


class DishIngredient(models.Model):
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.PROTECT)
    amount_grams = models.PositiveIntegerField()

    class Meta:
        unique_together = ("dish", "ingredient")

    def __str__(self):
        return f"{self.dish} - {self.ingredient} ({self.amount_grams}g)"


class Customer(models.Model):
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.full_name


class CafeOrder(models.Model):
    STATUS_CHOICES = [
        ("new", "New"),
        ("cooking", "Cooking"),
        ("done", "Done"),
        ("cancelled", "Cancelled"),
    ]
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name="orders")
    placed_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")

    def __str__(self):
        return f"Order #{self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(CafeOrder, on_delete=models.CASCADE, related_name="items")
    dish = models.ForeignKey(Dish, on_delete=models.PROTECT, related_name="order_items")
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.dish} x{self.quantity}"


class PreparationLog(models.Model):
    order_item = models.OneToOneField(OrderItem, on_delete=models.CASCADE, related_name="preparation")
    started_at = models.DateTimeField()
    finished_at = models.DateTimeField()

    @property
    def cooking_minutes(self):
        delta = self.finished_at - self.started_at
        return int(delta.total_seconds() // 60)

    def __str__(self):
        return f"Prep for item #{self.order_item_id}"


class Review(models.Model):
    order_item = models.OneToOneField(OrderItem, on_delete=models.CASCADE, related_name="review")
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for item #{self.order_item_id}"
