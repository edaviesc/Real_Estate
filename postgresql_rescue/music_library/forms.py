from django import forms
from .models import Album,Artist


class AlbumForm(forms.ModelForm):
    class Meta:
        model = Album
        fields = ["title", "artist", "release_Year", "is_Concept_Album", "genres"]

        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Album title"}
            ),
            "artist": forms.Select(attrs={"class": "form-control"}),
            "release_Year": forms.NumberInput(
                attrs={"class": "form-control", "min": 1900, "max": 2100}
            ),
            "is_Concept_Album": forms.CheckboxInput(
                attrs={"class": "form-control"}
            ),
            "genres": forms.SelectMultiple(
                attrs={"class": "form-control"}
            ),
        }
        help_texts = {
            "release_Year": "Enter a 4‑digit year between 1900 and 2100.",
        }

    def clean_release_Year(self):
        year = self.cleaned_data["release_Year"]
        if year < 1900 or year > 2100:
            raise forms.ValidationError("Release year must be between 1900 and 2100.")
        return year


class ArtistForm(forms.ModelForm):
    class Meta:
        model = Artist
        fields = ["name", "country", "genres"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "country": forms.TextInput(attrs={"class": "form-control"}),
            "genres": forms.SelectMultiple(attrs={"class": "form-control"}),
        }

class  ContactForm(forms.Form):
    subject = forms.CharField(max_length = 100)
    message = forms.CharField(widget = forms.Textarea)
    email = forms.EmailField()
    cc_myself = forms.BooleanField(required = False)