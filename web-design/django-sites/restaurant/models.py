import secrets
import string

from django.db import models


class MenuItem(models.Model):
    class Category(models.TextChoices):
        STARTER = "starter", "پیش‌غذا"
        MAIN = "main", "غذای اصلی"
        DESSERT = "dessert", "دسر"
        DRINK = "drink", "نوشیدنی"

    category = models.CharField("دسته‌بندی", max_length=12, choices=Category.choices)
    name = models.CharField("نام غذا", max_length=140)
    description = models.TextField("توضیحات", blank=True)
    price = models.BigIntegerField("قیمت (تومان)")
    tag = models.CharField("برچسب", max_length=40, blank=True, help_text="مثلاً: پیشنهاد سرآشپز، تند، گیاهی")
    icon = models.CharField("آیکون (ایموجی)", max_length=8, default="🍽️")
    available = models.BooleanField("در منو فعال است", default=True)

    class Meta:
        ordering = ["category", "name"]
        verbose_name = "قلم منو"
        verbose_name_plural = "قلم‌های منو"

    def __str__(self):
        return self.name


def make_reservation_code():
    alphabet = string.ascii_uppercase + string.digits
    return "ZR-" + "".join(secrets.choice(alphabet) for _ in range(6))


class Reservation(models.Model):
    class Status(models.TextChoices):
        CONFIRMED = "confirmed", "تأییدشده"
        PENDING = "pending", "در انتظار تأیید"
        CANCELLED = "cancelled", "لغوشده"

    name = models.CharField("نام مهمان", max_length=120)
    phone = models.CharField("موبایل", max_length=11)
    date = models.DateField("تاریخ")
    time = models.TimeField("ساعت")
    guests = models.PositiveSmallIntegerField("تعداد مهمان", default=2)
    occasion = models.CharField("مناسبت", max_length=80, blank=True)
    code = models.CharField("کد رزرو", max_length=12, unique=True, default=make_reservation_code)
    status = models.CharField("وضعیت", max_length=12, choices=Status.choices, default=Status.CONFIRMED)
    created_at = models.DateTimeField("تاریخ ثبت", auto_now_add=True)

    class Meta:
        ordering = ["date", "time"]
        verbose_name = "رزرو"
        verbose_name_plural = "رزروها"

    def __str__(self):
        return f"{self.code} — {self.name} ({self.date} {self.time})"
