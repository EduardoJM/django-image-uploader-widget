from django import forms
from django.core.exceptions import ValidationError

from .models import Album


class AlbumForm(forms.ModelForm):
    """Rejects edited RAW paths, as in docs/array_field/02-prevent-raw-change.md."""

    def clean(self):
        data = super().clean()
        saved = self.instance.images or []
        unknown = [
            value
            for value in data.get("images") or []
            if isinstance(value, str) and value not in saved
        ]
        if unknown:
            raise ValidationError("One of the non-changed value is corrupted.")
        return data

    class Meta:
        model = Album
        fields = "__all__"
