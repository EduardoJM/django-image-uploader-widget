# Removed Files

!!! warning "Database Information"

    Supported only on PostgreSQL Database's.

When an image is removed from an `ImageListField`, or the whole object is deleted, only the paths stored in the database change: **the files stay in the storage**. This is the same behavior as Django's `FileField` and `ImageField`, which never delete files, because the database transaction can still be rolled back and other rows may point to the same file.

If removed files must be deleted (for disk or bucket costs, or to really drop data users removed), delete them with signals after the transaction is committed:

```python
# signals.py
from django.db import transaction
from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver

from .models import Gallery


def delete_files(storage, names):
    for name in names:
        storage.delete(name)


def stored_names(images):
    # New uploads are still file objects here; only saved paths are strings.
    return {name for name in images or [] if isinstance(name, str)}


@receiver(pre_save, sender=Gallery)
def delete_removed_images(sender, instance, **kwargs):
    if not instance.pk:
        return
    old = sender.objects.filter(pk=instance.pk).values_list("images", flat=True).first()
    removed = stored_names(old) - stored_names(instance.images)
    if removed:
        storage = sender._meta.get_field("images").storage
        transaction.on_commit(lambda: delete_files(storage, removed))


@receiver(post_delete, sender=Gallery)
def delete_all_images(sender, instance, **kwargs):
    storage = sender._meta.get_field("images").storage
    names = stored_names(instance.images)
    transaction.on_commit(lambda: delete_files(storage, names))
```

Import the module in your app config `ready()` method so the receivers are registered. Only do this when no other row can reference the same paths.

## Widget and inline admin

`ImageUploaderWidget` and `ImageUploaderInline` use regular `ImageField`s, so clearing an image or deleting an inline row also keeps the file. For those fields, [django-cleanup](https://github.com/un1t/django-cleanup) deletes old files automatically; it does not handle `ImageListField`, which needs the signals above.
