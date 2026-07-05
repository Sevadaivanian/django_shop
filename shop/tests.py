from django.test import TestCase
from django.urls import reverse
from .models import Category, Product

class ShopModelsTestCase(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Электроника",
            slug="electronics"
        )
        self.product = Product.objects.create(
            category=self.category,
            name="Смартфон",
            slug="smartphone",
            price=19999.00,
            stock=10
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Электроника")
        self.assertEqual(self.category.slug, "electronics")
        self.assertEqual(str(self.category), "Электроника")

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Смартфон")
        self.assertEqual(self.product.price, 19999.00)
        self.assertEqual(self.product.stock, 10)
        self.assertTrue(self.product.available)
        self.assertEqual(str(self.product), "Смартфон")


class ShopViewsTestCase(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Электроника",
            slug="electronics"
        )
        self.product = Product.objects.create(
            category=self.category,
            name="Смартфон",
            slug="smartphone",
            price=19999.00,
            stock=10
        )

    def test_product_list_view(self):
        response = self.client.get(reverse('shop:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/product/list.html')
        self.assertContains(response, "Смартфон")

    def test_product_list_by_category_view(self):
        response = self.client.get(reverse('shop:product_list_by_category', args=[self.category.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/product/list.html')
        self.assertContains(response, "Смартфон")

    def test_product_detail_view(self):
        response = self.client.get(reverse('shop:product_detail', args=[self.product.id, self.product.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/product/detail.html')
        self.assertContains(response, "Смартфон")
        self.assertContains(response, "19999")
