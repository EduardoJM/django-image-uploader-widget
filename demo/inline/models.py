from django.db import models


class Gallery(models.Model):
    class Meta:
        verbose_name = "Inline: gallery"
        verbose_name_plural = "Inline: galleries"


class GalleryImage(models.Model):
    parent = models.ForeignKey(Gallery, related_name="items", on_delete=models.CASCADE)
    image = models.ImageField("Image")


class OrderedGallery(models.Model):
    class Meta:
        verbose_name = "Inline: ordered gallery"
        verbose_name_plural = "Inline: ordered galleries"


class OrderedGalleryImage(models.Model):
    parent = models.ForeignKey(
        OrderedGallery, related_name="items", on_delete=models.CASCADE
    )
    image = models.ImageField("Image", upload_to="admin_test")
    order = models.PositiveIntegerField("Order", default=1)


class CustomizedGallery(models.Model):
    class Meta:
        verbose_name = "Inline: custom texts and icons"
        verbose_name_plural = "Inline: custom texts and icons"


class CustomizedGalleryImage(models.Model):
    parent = models.ForeignKey(
        CustomizedGallery, related_name="items", on_delete=models.CASCADE
    )
    image = models.ImageField("Image")
