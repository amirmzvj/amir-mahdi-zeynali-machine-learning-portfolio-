from django.contrib import admin

from .models import MenuItem, Reservation


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "tag", "available"]
    list_filter = ["category", "available"]
    search_fields = ["name", "description", "tag"]
    list_editable = ["price", "available"]


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ["code", "name", "phone", "date", "time", "guests", "status"]
    list_filter = ["status", "date"]
    search_fields = ["code", "name", "phone"]
    readonly_fields = ["code", "created_at"]
