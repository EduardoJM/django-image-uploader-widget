from demo.widget.forms import ImageWidgetForm
from demo.widget.models import OptionalImage, RequiredImage


class RequiredImageForm(ImageWidgetForm):
    class Meta(ImageWidgetForm.Meta):
        model = RequiredImage


class OptionalImageForm(ImageWidgetForm):
    class Meta(ImageWidgetForm.Meta):
        model = OptionalImage
