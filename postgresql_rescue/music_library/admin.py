from django.contrib import admin
from .models import Artist, Album, Track, Genre

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'display_genres')
    search_fields = ('name', 'genres__name', 'country')
    filter_horizontal = ("genres", )

    def display_genres(self, obj):
        return ", ".join([genre.name for genre in obj.genres.all()])

    display_genres.short_description = "genres"


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'release_Year', 'is_Concept_Album')
    list_filter = ('title', 'release_Year', 'is_Concept_Album', 'genres')
    search_fields = ('title', 'artist__name')
    filter_horizontal = ('genres',)

@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = ('title', 'album', 'track_Number', 'duration_Seconds')
    list_filter = ('album',)
    search_fields = ('title', 'album__title')
# Register your models here.
