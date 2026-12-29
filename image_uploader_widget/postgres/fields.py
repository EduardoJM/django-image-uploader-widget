import datetime
import os
import pathlib
import posixpath
from typing import Optional

from django.contrib.postgres.fields import ArrayField
from django.core.exceptions import SuspiciousFileOperation
from django.core.files.storage import Storage, default_storage
from django.core.files.utils import validate_file_name
from django.db.models import ImageField
from django.db.models.fields.files import FieldFile

from .forms import ImageListFormField


class _ImageName(str):
    """A stored path that keeps string semantics and resolves URLs on demand."""

    def __new__(cls, name, storage):
        instance = super().__new__(cls, name)
        instance.storage = storage
        return instance

    def __getnewargs__(self):
        return self.name, self.storage

    @property
    def name(self):
        return str(self)

    @property
    def url(self):
        return self.storage.url(self.name)


class ImageListField(ArrayField):
    def __init__(
        self,
        *args,
        max_length: int = 150,
        storage: Optional[Storage] = None,
        upload_to: str = "",
        max_images=1000,
        **kwargs,
    ):
        self.max_length = max_length or 150
        self.storage = storage or default_storage
        if callable(self.storage):
            # Keep the callable so deconstruct() can reference it, like FileField.
            self._storage_callable = self.storage
            self.storage = self.storage()
        self.upload_to = upload_to or ""
        self.max_images = max_images
        kwargs["base_field"] = ImageField(
            max_length=self.max_length, upload_to=upload_to, storage=storage
        )
        super().__init__(
            *args,
            **kwargs,
        )

    def from_db_value(self, value, expression, connection):
        if value is None:
            return None
        return [
            _ImageName(name, self.storage) if name is not None else None
            for name in value
        ]

    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        path = "image_uploader_widget.postgres.fields.ImageListField"
        kwargs.update(
            {
                "base_field": self.base_field.clone(),
                "size": self.size,
                "max_length": self.max_length,
                "upload_to": self.upload_to,
            }
        )
        if self.storage is not default_storage:
            kwargs["storage"] = getattr(self, "_storage_callable", self.storage)
        return name, path, args, kwargs

    def generate_filename(self, instance, filename):
        """
        Apply (if callable) or prepend (if a string) upload_to to the filename,
        then delegate further processing of the name to the storage backend.
        Until the storage layer, all file paths are expected to be Unix style
        (with forward slashes).
        """
        if callable(self.upload_to):
            filename = self.upload_to(instance, filename)
        else:
            dirname = datetime.datetime.now().strftime(str(self.upload_to))
            filename = posixpath.join(dirname, filename)
        filename = validate_file_name(filename, allow_relative_path=True)
        return self.storage.generate_filename(filename)

    def _get_file(self, instance, file):
        if isinstance(file, str):
            return FieldFile(instance, self, file)

        field_file = FieldFile(instance, self, file.name)
        field_file.file = file
        field_file._committed = False
        return field_file

    def pre_save(self, model_instance, add):
        value = super().pre_save(model_instance, add)
        if value is None:
            return None
        value = [self._get_file(model_instance, item) for item in value]

        for file in value:
            if file and not file._committed:
                file.save(file.name, file.file, save=False)

        # FieldFile.save() assigns its own name to the instance attribute,
        # replacing the whole list: put the list of saved names back. Django
        # 6.0+ saves that attribute, so without this the first path would be
        # stored as an array of characters.
        names = [_ImageName(file.name, self.storage) for file in value]
        setattr(model_instance, self.attname, names)
        return names

    def save_form_data(self, instance, data):
        if not data:
            data = []
        # Paths come from a client-side hidden input: only keep the ones
        # already stored on the instance, so users cannot reference
        # arbitrary files from the storage.
        current = getattr(instance, self.attname) or []
        allowed = {getattr(item, "name", item) for item in current}
        data = [item for item in data if not isinstance(item, str) or item in allowed]
        return super().save_form_data(instance, data)

    def formfield(self, **kwargs):
        return super().formfield(
            **{
                "form_class": ImageListFormField,
                # self.max_length is reset to None by Field.__init__; the base
                # field holds the configured file name length.
                "max_length": self.base_field.max_length,
                # Set by Django for callable defaults (default=list): a list of
                # images cannot be read back from a single hidden input.
                "show_hidden_initial": False,
                **kwargs,
                "max_images": self.max_images,
                "storage": self.storage,
            }
        )
