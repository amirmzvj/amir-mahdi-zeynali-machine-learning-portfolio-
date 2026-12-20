from django.test import TestCase
from django.urls import reverse

from . import cart as cart_lib
from .models import Order, Product


def make_product(**kwargs):
    defaults = dict(category="home", name="محصول آزمایشی", slug="test-product",
                    price=500_000, stock=10, description="توضیح آزمایشی")
    defaults.update(kwargs)
    return Product.objects.create(**defaults)


class ShopListTests(TestCase):
    def setUp(self):
        self.p1 = make_product()
        self.p2 = make_product(name="قهوهٔ آزمایشی", slug="test-coffee", category="food", price=300_000)

    def test_list_ok(self):
        response = self.client.get(reverse("shop:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "محصول آزمایشی")

    def test_search_and_category_filter(self):
        response = self.client.get(reverse("shop:list"), {"q": "قهوه"})
        self.assertContains(response, "قهوهٔ آزمایشی")
        self.assertNotContains(response, "محصول آزمایشی")
        response = self.client.get(reverse("shop:list"), {"category": "home"})
        self.assertContains(response, "محصول آزمایشی")
        self.assertNotContains(response, "قهوهٔ آزمایشی")

    def test_sort_price_asc(self):
        response = self.client.get(reverse("shop:list"), {"sort": "price-asc"})
        products = list(response.context["products"])
        self.assertEqual([p.price for p in products], [300_000, 500_000])

    def test_detail_ok(self):
        response = self.client.get(self.p1.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "توضیح آزمایشی")


class CartAndCheckoutTests(TestCase):
    def setUp(self):
        self.product = make_product(price=1_000_000)

    def test_cart_add_and_totals_with_coupon_and_shipping(self):
        self.client.post(reverse("shop:cart_add", args=[self.product.id]), {"quantity": 1})
        response = self.client.get(reverse("shop:cart"))
        cart = response.context["cart"]
        self.assertEqual(cart["subtotal"], 1_000_000)
        self.assertEqual(cart["shipping"], cart_lib.SHIPPING_FEE)  # below free threshold
        self.assertEqual(cart["total"], 1_000_000 + cart_lib.SHIPPING_FEE)

        self.client.post(reverse("shop:cart"), {"coupon": "DEMO10"})
        cart = self.client.get(reverse("shop:cart")).context["cart"]
        self.assertEqual(cart["discount"], 100_000)
        self.assertEqual(cart["total"], 900_000 + cart_lib.SHIPPING_FEE)

    def test_free_shipping_above_threshold(self):
        self.client.post(reverse("shop:cart_add", args=[self.product.id]), {"quantity": 2})
        cart = self.client.get(reverse("shop:cart")).context["cart"]
        self.assertEqual(cart["shipping"], 0)
        self.assertEqual(cart["total"], 2_000_000)

    def test_cart_update_and_remove(self):
        self.client.post(reverse("shop:cart_add", args=[self.product.id]), {"quantity": 1})
        self.client.post(reverse("shop:cart_update", args=[self.product.id]), {"quantity": 3})
        cart = self.client.get(reverse("shop:cart")).context["cart"]
        self.assertEqual(cart["count"], 3)
        self.client.post(reverse("shop:cart_remove", args=[self.product.id]))
        cart = self.client.get(reverse("shop:cart")).context["cart"]
        self.assertEqual(cart["items"], [])

    def test_checkout_creates_order_and_clears_cart(self):
        self.client.post(reverse("shop:cart_add", args=[self.product.id]), {"quantity": 2})
        response = self.client.post(reverse("shop:checkout"), {
            "name": "کاربر آزمایشی", "phone": "09123456789",
            "city": "تبریز", "address": "خیابان آزمایشی، پلاک ۱",
        })
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.get()
        self.assertEqual(order.total, 2_000_000)
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.items.get().quantity, 2)
        self.assertRedirects(response, reverse("shop:success", args=[order.id]))
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 8)
        cart = self.client.get(reverse("shop:cart")).context["cart"]
        self.assertEqual(cart["items"], [])

    def test_checkout_invalid_phone_rejected(self):
        self.client.post(reverse("shop:cart_add", args=[self.product.id]), {"quantity": 1})
        response = self.client.post(reverse("shop:checkout"), {
            "name": "کاربر", "phone": "123", "city": "تبریز", "address": "نشانی",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Order.objects.count(), 0)
