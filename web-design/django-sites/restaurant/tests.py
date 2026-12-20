from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import MenuItem, Reservation


class RestaurantTests(TestCase):
    def setUp(self):
        MenuItem.objects.create(category="main", name="چلوکباب آزمایشی", price=500_000,
                                tag="پیشنهاد سرآشپز", description="توضیح")
        MenuItem.objects.create(category="dessert", name="شله‌زرد آزمایشی", price=100_000)

    def test_home_ok_and_menu_grouped(self):
        response = self.client.get(reverse("restaurant:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "چلوکباب آزمایشی")
        self.assertContains(response, "شله‌زرد آزمایشی")
        groups = {g["value"]: g["items"] for g in response.context["menu"]}
        self.assertEqual(len(groups["main"]), 1)
        self.assertEqual(len(groups["dessert"]), 1)

    def test_valid_reservation_creates_code_and_redirects(self):
        future = (date.today() + timedelta(days=7)).isoformat()
        response = self.client.post(reverse("restaurant:reserve"), {
            "name": "مهمان آزمایشی", "phone": "09123456789", "date": future,
            "time": "19:30", "guests": 4, "occasion": "تولد",
        })
        self.assertEqual(Reservation.objects.count(), 1)
        reservation = Reservation.objects.get()
        self.assertTrue(reservation.code.startswith("ZR-"))
        self.assertRedirects(response, reverse("restaurant:confirmation", args=[reservation.code]))
        page = self.client.get(reverse("restaurant:confirmation", args=[reservation.code]))
        self.assertContains(page, reservation.code)

    def test_invalid_reservation_past_date_and_bad_phone(self):
        past = (date.today() - timedelta(days=1)).isoformat()
        response = self.client.post(reverse("restaurant:reserve"), {
            "name": "مهمان", "phone": "123", "date": past, "time": "19:30", "guests": 2,
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Reservation.objects.count(), 0)
        self.assertTrue(response.context["form"].errors)

    def test_invalid_reservation_too_many_guests(self):
        future = (date.today() + timedelta(days=3)).isoformat()
        response = self.client.post(reverse("restaurant:reserve"), {
            "name": "مهمان", "phone": "09123456789", "date": future,
            "time": "20:00", "guests": 50,
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Reservation.objects.count(), 0)
