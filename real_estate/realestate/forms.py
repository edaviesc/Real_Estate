from django import forms
from .models import Property


class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        exclude = ["agent", "slug", "created_at", "updated_at"]

        widgets = {
            "description": forms.Textarea(attrs={
                "rows": 4,
                "class": "form-control"
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control"
            }),
            "city": forms.TextInput(attrs={
                "class": "form-control"
            }),
            "status": forms.Select(attrs={
                "class": "form-select"
            }),
            "property_type": forms.Select(attrs={
                "class": "form-select"
            }),
        }