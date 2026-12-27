from itertools import chain

from django import forms
from django.contrib.postgres.utils import prefix_validation_error
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from .widget import ImageUploaderArrayWidget


class ImageListFormField(forms.Field):
    default_error_messages = {
        "item_invalid": _("Item %(name)s in the array did not validate:"),
        "max_images": _("Ensure this field has no more than %(max)s images."),
    }

    def __init__(self, max_images=1000, storage=None, **kwargs):
        kwargs.pop("base_field")
        self.max_length = kwargs.pop("max_length", None) or 150
        self.max_images = max_images
        self.base_field = forms.ImageField(max_length=self.max_length)
        widget = ImageUploaderArrayWidget(max_images=max_images, storage=storage)
        kwargs.setdefault("widget", widget)
        super().__init__(**kwargs)

    def to_python(self, value):
        value = super().to_python(value)
        return [self.base_field.to_python(item) for item in value]

    def clean(self, value):
        # Disabled fields are cleaned with their initial value, which may be None.
        value = value or []
        cleaned_data = []
        errors = []

        max_size = len(value)
        for index in range(max_size):
            item = value[index]
            if isinstance(item, str):
                cleaned_data.append(item)
                continue

            file_name = item.name
            try:
                cleaned_item = self.base_field.clean(item)
                cleaned_data.append(cleaned_item)
            except ValidationError as error:
                errors.append(
                    prefix_validation_error(
                        error,
                        self.error_messages["item_invalid"],
                        code="item_invalid",
                        params={"name": file_name},
                    )
                )
                cleaned_data.append(None)
            else:
                errors.append(None)

        errors = list(filter(None, errors))
        if errors:
            raise ValidationError(list(chain.from_iterable(errors)))
        if len(cleaned_data) > self.max_images:
            raise ValidationError(
                self.error_messages["max_images"],
                code="max_images",
                params={"max": self.max_images},
            )
        self.validate(cleaned_data)
        self.run_validators(cleaned_data)
        return cleaned_data

    def bound_data(self, data, initial):
        # Used to render the submitted form again. Paths come from a client-side
        # hidden input: only keep the initial ones, so the widget does not
        # expose the storage URL of arbitrary files.
        if self.disabled:
            return initial
        allowed = {getattr(item, "name", item) for item in initial or []}
        return [
            item for item in data or [] if not isinstance(item, str) or item in allowed
        ]

    def has_changed(self, initial, data):
        try:
            data = self.to_python(data)
        except ValidationError:
            pass
        else:
            if initial in self.empty_values and data in self.empty_values:
                return False
        return super().has_changed(initial, data)
