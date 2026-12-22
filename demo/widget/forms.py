from django import forms

from image_uploader_widget.widgets import ImageUploaderWidget

from .models import CustomizedImage


class ImageWidgetForm(forms.ModelForm):
    """Renders the ``image`` field of any model with the widget."""

    class Meta:
        widgets = {
            "image": ImageUploaderWidget(),
        }
        fields = "__all__"


class CustomizedImageForm(forms.ModelForm):
    class Meta:
        model = CustomizedImage
        widgets = {
            "image": ImageUploaderWidget(
                drop_icon="@drop_icon@",
                drop_text="@drop_text@",
                empty_icon="@empty_icon@",
                empty_text="@empty_text@",
            ),
        }
        fields = "__all__"
