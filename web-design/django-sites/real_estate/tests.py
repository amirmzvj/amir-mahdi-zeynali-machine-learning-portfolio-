from django.test import TestCase
from django.urls import reverse

from .models import Agent, Listing
from .views import mortgage_math


class ListingTests(TestCase):
    def setUp(self):
        agent = Agent.objects.create(name="مشاور آزمایشی", phone="09120000000")
        self.tehran = Listing.objects.create(
            title="آپارتمان تهران آزمایشی", city="تهران", neighborhood="ونک",
            type="apartment", price=5_000_000_000, area=100, rooms=2, agent=agent)
        self.tabriz = Listing.objects.create(
            title="ویلای تبریز آزمایشی", city="تبریز", neighborhood="خاوران",
            type="villa", price=9_000_000_000, area=300, rooms=4, agent=agent)

    def test_list_ok(self):
        response = self.client.get(reverse("real_estate:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "آپارتمان تهران آزمایشی")
        self.assertContains(response, "ویلای تبریز آزمایشی")

    def test_filters_city_type_price_rooms_search(self):
        url = reverse("real_estate:list")
        r = self.client.get(url, {"city": "تبریز"})
        self.assertContains(r, "ویلای تبریز آزمایشی")
        self.assertNotContains(r, "آپارتمان تهران آزمایشی")

        r = self.client.get(url, {"type": "apartment"})
        self.assertContains(r, "آپارتمان تهران آزمایشی")
        self.assertNotContains(r, "ویلای تبریز آزمایشی")

        r = self.client.get(url, {"max_price": 6_000_000_000})
        self.assertEqual(len(r.context["listings"]), 1)

        r = self.client.get(url, {"rooms": 3})
        self.assertEqual([l.title for l in r.context["listings"]], ["ویلای تبریز آزمایشی"])

        r = self.client.get(url, {"q": "ونک"})
        self.assertEqual(len(r.context["listings"]), 1)

    def test_detail_ok(self):
        response = self.client.get(self.tehran.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "مشاور آزمایشی")

    def test_favorites_toggle_in_session(self):
        self.client.post(reverse("real_estate:toggle_favorite", args=[self.tehran.id]))
        response = self.client.get(reverse("real_estate:favorites"))
        self.assertContains(response, "آپارتمان تهران آزمایشی")
        self.client.post(reverse("real_estate:toggle_favorite", args=[self.tehran.id]))
        response = self.client.get(reverse("real_estate:favorites"))
        self.assertNotContains(response, "آپارتمان تهران آزمایشی")


class MortgageTests(TestCase):
    def test_mortgage_math_known_value(self):
        # 1,200,000 loan, 0% interest, 1 year -> exactly 100,000/month.
        result = mortgage_math(price=1_200_000, down_payment=0, annual_rate=0, years=1)
        self.assertEqual(result["monthly_payment"], 100_000)
        self.assertEqual(result["total_interest"], 0)
        # With interest the payment must exceed principal/months.
        result = mortgage_math(price=3_000_000_000, down_payment=1_000_000_000,
                               annual_rate=18, years=10)
        self.assertEqual(result["principal"], 2_000_000_000)
        self.assertEqual(result["months"], 120)
        self.assertGreater(result["monthly_payment"], 2_000_000_000 // 120)
        self.assertAlmostEqual(result["total_interest"],
                               result["total_payment"] - result["principal"], delta=2)

    def test_mortgage_api_ok(self):
        response = self.client.get(reverse("real_estate:mortgage_api"), {
            "price": 1_200_000, "down_payment": 0, "annual_rate": 0, "years": 1,
        })
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["monthly_payment"], 100_000)
        self.assertEqual(data["principal"], 1_200_000)

    def test_mortgage_api_invalid(self):
        response = self.client.get(reverse("real_estate:mortgage_api"), {
            "price": 100, "down_payment": 200, "annual_rate": 18, "years": 10,
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_calculator_page(self):
        response = self.client.get(reverse("real_estate:calculator"), {
            "price": 1_200_000, "down_payment": 0, "annual_rate": 0, "years": 1,
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["result"]["monthly_payment"], 100_000)
