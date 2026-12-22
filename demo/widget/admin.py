from django.contrib import admin

from . import forms, models


@admin.register(models.OptionalImage, models.RequiredImage)
class ImageAdmin(admin.ModelAdmin):
    form = forms.ImageWidgetForm


@admin.register(models.CustomizedImage)
class CustomizedImageAdmin(admin.ModelAdmin):
    form = forms.CustomizedImageForm


# The widget inside regular Django inlines.


class StackedOptionalImageInline(admin.StackedInline):
    model = models.StackedOptionalImage
    form = forms.ImageWidgetForm
    extra = 0


@admin.register(models.StackedOptionalImages)
class StackedOptionalImagesAdmin(admin.ModelAdmin):
    inlines = [StackedOptionalImageInline]


class TabularOptionalImageInline(admin.TabularInline):
    model = models.TabularOptionalImage
    form = forms.ImageWidgetForm
    extra = 0


@admin.register(models.TabularOptionalImages)
class TabularOptionalImagesAdmin(admin.ModelAdmin):
    inlines = [TabularOptionalImageInline]


class StackedRequiredImageInline(admin.StackedInline):
    model = models.StackedRequiredImage
    form = forms.ImageWidgetForm
    extra = 0


@admin.register(models.StackedRequiredImages)
class StackedRequiredImagesAdmin(admin.ModelAdmin):
    inlines = [StackedRequiredImageInline]


class TabularRequiredImageInline(admin.TabularInline):
    model = models.TabularRequiredImage
    form = forms.ImageWidgetForm
    extra = 0


@admin.register(models.TabularRequiredImages)
class TabularRequiredImagesAdmin(admin.ModelAdmin):
    inlines = [TabularRequiredImageInline]
