from django.contrib import admin

from . import forms, models


@admin.register(models.Album)
class AlbumAdmin(admin.ModelAdmin):
    form = forms.AlbumForm
