from django.db import models
from django.urls import reverse


class Product(models.Model):
    class Category(models.TextChoices):
        HOME = "home", "خانه و آشپزخانه"
        BEAUTY = "beauty", "زیبایی و مراقبت"
        DIGITAL = "digital", "کالای دیجیتال"
        FOOD = "food", "خوراکی و نوشیدنی"
        FASHION = "fashion", "پوشاک و اکسسوری"

    category = models.CharField("دسته‌بندی", max_length=20, choices=Category.choices)
    name = models.CharField("نام محصول", max_length=160)
    slug = models.SlugField("اسلاگ", max_length=180, unique=True, allow_unicode=True)
    price = models.BigIntegerField("قیمت (تومان)")
    old_price = models.BigIntegerField("قیمت قبل از تخفیف (تومان)", null=True, blank=True)
    rating = models.DecimalField("امتیاز", max_digits=2, decimal_places=1, default="4.5")
    stock = models.PositiveIntegerField("موجودی", default=10)
    description = models.TextField("توضیحات", blank=True)
    icon = models.CharField("آیکون (ایموجی)", max_length=8, default="🛍️")
    featured = models.BooleanField("محصول ویژه", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "name"]
        verbose_name = "محصول"
        verbose_name_plural = "محصول‌ها"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("shop:detail", kwargs={"slug": self.slug})

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return round((1 - self.price / self.old_price) * 100)
        return 0

    @property
    def in_stock(self):
        return self.stock > 0


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "در انتظار بررسی"
        PAID = "paid", "پرداخت‌شده"
        SHIPPED = "shipped", "ارسال‌شده"
        DELIVERED = "delivered", "تحویل‌شده"
        CANCELLED = "cancelled", "لغوشده"

    name = models.CharField("نام و نام خانوادگی", max_length=120)
    phone = models.CharField("موبایل", max_length=11)
    city = models.CharField("شهر", max_length=80)
    address = models.TextField("نشانی")
    subtotal = models.BigIntegerField("جمع کالاها (تومان)", default=0)
    discount = models.BigIntegerField("تخفیف (تومان)", default=0)
    shipping = models.BigIntegerField("هزینه ارسال (تومان)", default=0)
    total = models.BigIntegerField("مبلغ قابل پرداخت (تومان)")
    status = models.CharField("وضعیت", max_length=12, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField("تاریخ ثبت", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "سفارش"
        verbose_name_plural = "سفارش‌ها"

    def __str__(self):
        return f"سفارش #{self.pk} — {self.name}"

    @property
    def code(self):
        return f"AVA-{self.pk:05d}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items", verbose_name="سفارش")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="محصول")
    name = models.CharField("نام محصول (اسنپ‌شات)", max_length=160)
    price = models.BigIntegerField("قیمت واحد (تومان)")
    quantity = models.PositiveIntegerField("تعداد", default=1)

    class Meta:
        verbose_name = "قلم سفارش"
        verbose_name_plural = "قلم‌های سفارش"

    def __str__(self):
        return f"{self.name} × {self.quantity}"

    @property
    def line_total(self):
        return self.price * self.quantity
