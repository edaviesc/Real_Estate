from django import forms
from .models import Album,Artist


class AlbumForm(forms.ModelForm):
    class Meta:
        model = Album
        fields = ["title", "artist", "release_Year", "is_Concept_Album", "genres"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "artist": forms.Select(attrs={"class": "form-control"}),
            "release_Year": forms.NumberInput(attrs={"class": "form-control"}),
            "is_Concept_Album": forms.CheckboxInput(),
            "genres": forms.SelectMultiple(attrs={"class": "form-control"}),
        }


class ArtistForm(forms.ModelForm):
    class Meta:
        model = Artist
        fields = ["name", "country", "genres"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "country": forms.TextInput(attrs={"class": "form-control"}),
            "genres": forms.SelectMultiple(attrs={"class": "form-control"}),
        }