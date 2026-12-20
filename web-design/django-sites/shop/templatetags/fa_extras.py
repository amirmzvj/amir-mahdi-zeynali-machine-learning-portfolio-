"""Persian number formatting shared by all three demo sites."""
from django import template

register = template.Library()

_FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


@register.filter
def fa_number(value):
    """1234567 -> ۱٬۲۳۴٬۵۶۷ (Persian digits with thousand separators)."""
    try:
        number = int(round(float(value)))
    except (TypeError, ValueError):
        return value
    return f"{number:,}".replace(",", "٬").translate(_FA_DIGITS)


@register.filter
def fa_digits(value):
    """Convert any Latin digits in the value to Persian digits."""
    return str(value).translate(_FA_DIGITS)
