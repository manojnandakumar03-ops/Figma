from django.contrib import admin
from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "time", "venue", "available_seats")
    search_fields = ("title", "venue")
    list_filter = ("date",)


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "event", "email", "phone", "registered_at")
    search_fields = ("full_name", "email")
    list_filter = ("event",)
