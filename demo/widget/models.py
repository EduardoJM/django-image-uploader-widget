from django.db import models


class OptionalImage(models.Model):
    image = models.ImageField("Image", null=True, blank=True)

    class Meta:
        verbose_name = "Widget: optional image"
        verbose_name_plural = "Widget: optional images"

    def __str__(self):
        return f"Optional image #{self.pk}"


class RequiredImage(models.Model):
    image = models.ImageField("Image")

    class Meta:
        verbose_name = "Widget: required image"
        verbose_name_plural = "Widget: required images"

    def __str__(self):
        return f"Required image #{self.pk}"


class CustomizedImage(models.Model):
    image = models.ImageField("Image")

    class Meta:
        verbose_name = "Widget: custom texts and icons"
        verbose_name_plural = "Widget: custom texts and icons"

    def __str__(self):
        return f"Customized image #{self.pk}"


# The widget inside regular Django inlines.


class StackedOptionalImages(models.Model):
    class Meta:
        verbose_name = "Widget: optional images in a stacked inline"
        verbose_name_plural = "Widget: optional images in a stacked inline"


class StackedOptionalImage(models.Model):
    parent = models.ForeignKey(StackedOptionalImages, on_delete=models.CASCADE)
    image = models.ImageField("Image", null=True, blank=True)


class TabularOptionalImages(models.Model):
    class Meta:
        verbose_name = "Widget: optional images in a tabular inline"
        verbose_name_plural = "Widget: optional images in a tabular inline"


class TabularOptionalImage(models.Model):
    parent = models.ForeignKey(TabularOptionalImages, on_delete=models.CASCADE)
    image = models.ImageField("Image", null=True, blank=True)


class StackedRequiredImages(models.Model):
    class Meta:
        verbose_name = "Widget: required images in a stacked inline"
        verbose_name_plural = "Widget: required images in a stacked inline"


class StackedRequiredImage(models.Model):
    parent = models.ForeignKey(StackedRequiredImages, on_delete=models.CASCADE)
    image = models.ImageField("Image")


class TabularRequiredImages(models.Model):
    class Meta:
        verbose_name = "Widget: required images in a tabular inline"
        verbose_name_plural = "Widget: required images in a tabular inline"


class TabularRequiredImage(models.Model):
    parent = models.ForeignKey(TabularRequiredImages, on_delete=models.CASCADE)
    image = models.ImageField("Image")
