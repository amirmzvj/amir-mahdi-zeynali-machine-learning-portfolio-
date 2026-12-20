from django.contrib import admin

from .models import Agent, Listing


@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ["name", "phone", "rating", "specialty"]
    search_fields = ["name", "specialty"]


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ["title", "city", "neighborhood", "type", "price", "area", "rooms", "agent", "featured"]
    list_filter = ["city", "type", "featured", "rooms"]
    search_fields = ["title", "neighborhood", "description"]
    list_editable = ["price", "featured"]
