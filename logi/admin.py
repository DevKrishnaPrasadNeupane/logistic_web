from django.contrib import admin
from .models import Slider,FleetImage
from django.utils.html import format_html

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'image_preview', 'order')
    list_editable = ('order',)
    search_fields = ('title', 'description')
    ordering = ('order',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" style="border-radius:8px;"/>', obj.image.url)
        return "-"
    image_preview.short_description = 'Preview'



@admin.register(FleetImage)
class FleetImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'image', 'created_at')
