import re

from django import forms

PHONE_RE = re.compile(r"^09\d{9}$")


class CheckoutForm(forms.Form):
    name = forms.CharField(label="نام و نام خانوادگی", max_length=120)
    phone = forms.CharField(label="موبایل", max_length=11)
    city = forms.CharField(label="شهر", max_length=80)
    address = forms.CharField(label="نشانی کامل", widget=forms.Textarea(attrs={"rows": 3}))

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not PHONE_RE.match(phone):
            raise forms.ValidationError("شماره موبایل باید ۱۱ رقم و با ۰۹ شروع شود.")
        return phone
