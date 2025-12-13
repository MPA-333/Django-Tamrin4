from django.contrib import admin
from app.workshop.models import Workshop, WorkshopStatus, WorkshopGallery


@admin.register(WorkshopStatus)
class WorkshopStatusAdmin(admin.ModelAdmin):
    list_display = [
        "code",
        "title",
    ]


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = [
        "title",
        "image",
        "dateTime",
        "place",
        "teacher",
        "information",
        "registration",
        "report",
        "seen",
        "registerDate",
        "status",
        "isActive",
    ]


@admin.register(WorkshopGallery)
class WorkshopGalleryAdmin(admin.ModelAdmin):
    list_display = [
        "workshop",
        "image",
    ]