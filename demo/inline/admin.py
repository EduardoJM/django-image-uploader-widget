from django.contrib import admin

from image_uploader_widget.admin import ImageUploaderInline, OrderedImageUploaderInline

from . import models


class GalleryImageInline(ImageUploaderInline):
    model = models.GalleryImage
    max_num = 2


@admin.register(models.Gallery)
class GalleryAdmin(admin.ModelAdmin):
    inlines = [GalleryImageInline]


class OrderedGalleryImageInline(OrderedImageUploaderInline):
    model = models.OrderedGalleryImage


@admin.register(models.OrderedGallery)
class OrderedGalleryAdmin(admin.ModelAdmin):
    inlines = [OrderedGalleryImageInline]


class CustomizedGalleryImageInline(ImageUploaderInline):
    model = models.CustomizedGalleryImage
    add_image_text = "add_image_text"
    drop_text = "drop_text"
    empty_text = "empty_text"

    def get_empty_icon(self, request):
        return "empty_icon"

    def get_add_icon(self, request):
        return "add_icon"

    def get_drop_icon(self, request):
        return "drop_icon"


@admin.register(models.CustomizedGallery)
class CustomizedGalleryAdmin(admin.ModelAdmin):
    inlines = [CustomizedGalleryImageInline]
