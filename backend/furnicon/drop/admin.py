from django.contrib import admin
from .models import Drop


@admin.register(Drop)
class DropAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "start_time", "end_time", "is_active")
    list_filter = ("status", "is_active")
    search_fields = ("name",)
    ordering = ("-start_time",)
