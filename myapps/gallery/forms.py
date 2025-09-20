from django import forms
from .models import Photo

class UploadForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ["title", "description", "image", "categories"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "categories": forms.SelectMultiple(attrs={"class": "form-select"}),
        }
