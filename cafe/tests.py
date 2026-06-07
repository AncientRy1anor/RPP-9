from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Category


class AuthPagesTests(TestCase):
    def test_register_page_is_available(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)

    def test_login_page_is_available(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)

    def test_protected_page_requires_auth(self):
        response = self.client.get(reverse("dish_list"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)


class ModelsTests(TestCase):
    def test_category_str(self):
        category = Category.objects.create(name="Desserts")
        self.assertEqual(str(category), "Desserts")

    def test_user_creation(self):
        user = get_user_model().objects.create_user(
            username="testuser",
            password="testpass123",
        )
        self.assertEqual(user.username, "testuser")
