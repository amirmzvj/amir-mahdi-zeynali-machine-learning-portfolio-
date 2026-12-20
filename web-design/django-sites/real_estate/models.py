from django.db import models
from django.urls import reverse


class Agent(models.Model):
    name = models.CharField("نام مشاور", max_length=120)
    phone = models.CharField("موبایل", max_length=11)
    rating = models.DecimalField("امتیاز", max_digits=2, decimal_places=1, default="4.8")
    specialty = models.CharField("تخصص", max_length=120, blank=True)
    icon = models.CharField("آیکون (ایموجی)", max_length=8, default="🧑‍💼")

    class Meta:
        ordering = ["-rating", "name"]
        verbose_name = "مشاور املاک"
        verbose_name_plural = "مشاوران املاک"

    def __str__(self):
        return self.name


class Listing(models.Model):
    class Type(models.TextChoices):
        APARTMENT = "apartment", "آپارتمان"
        VILLA = "villa", "ویلا"
        PENTHOUSE = "penthouse", "پنت‌هاوس"
        OFFICE = "office", "دفتر کار"

    title = models.CharField("عنوان آگهی", max_length=180)
    city = models.CharField("شهر", max_length=60)
    neighborhood = models.CharField("محله", max_length=80)
    type = models.CharField("نوع ملک", max_length=12, choices=Type.choices)
    price = models.BigIntegerField("قیمت (تومان)")
    area = models.PositiveIntegerField("متراژ (متر مربع)")
    rooms = models.PositiveSmallIntegerField("تعداد اتاق", default=2)
    baths = models.PositiveSmallIntegerField("سرویس بهداشتی", default=1)
    year = models.PositiveSmallIntegerField("سال ساخت", default=1402)
    description = models.TextField("توضیحات", blank=True)
    agent = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True, blank=True,
                              related_name="listings", verbose_name="مشاور")
    featured = models.BooleanField("آگهی ویژه", default=False)
    icon = models.CharField("آیکون (ایموجی)", max_length=8, default="🏠")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "-created_at"]
        verbose_name = "آگهی ملک"
        verbose_name_plural = "آگهی‌های ملک"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("real_estate:detail", kwargs={"pk": self.pk})

    @property
    def price_per_meter(self):
        return round(self.price / self.area) if self.area else 0
