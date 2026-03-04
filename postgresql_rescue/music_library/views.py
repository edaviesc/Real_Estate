from django.shortcuts import render, get_object_or_404, redirect
from .models import Artist, Album, Track


''' def album_list(request):
    # Displays list of all albums

    albums = Album.objects.select_related("artist").all().order_by("title")

    context = {
        "albums": albums,
        "total": albums.count(),
    }

    return render(request, "music_library/album_list.html", context)
'''

def album_list(request):
    # Read artist filter from query parameter
    artist_id = request.GET.get("artist_id")

    albums = Album.objects.select_related("artist").all().order_by("title")

    # Filter albums if artist selected
    if artist_id:
        albums = albums.filter(artist_id=artist_id)

    # Get artists for dropdown
    artists = Artist.objects.all().order_by("name")

    context = {
        "albums": albums,
        "artists": artists,
        "artist_id": artist_id,
        "total": albums.count(),
    }

    return render(request, "music_library/album_list.html", context)

def album_create(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        artist_id = request.POST.get("artist_id")
        release_year = request.POST.get("release_Year") or None
        is_concept = request.POST.get("is_Concept_Album") == "on"

        artist = get_object_or_404(Artist, pk = artist_id)
        album = Album.objects.create(
            title = title,
            artist = artist,
            release_Year = release_year,
            is_Concept_Album = is_concept,
        )

        messages.success(request, f"Album '{album.title}' created.")

        return redirect("album_detail", pk=album.pk)

    return render(request, "music_library/album_form.html", {"album" : None})

def album_update(request, pk):
    """
    Edit an existing album.
    """
    album = get_object_or_404(Album, pk=pk)

    if request.method == "POST":
        album.title = request.POST.get("title")
        artist_id = request.POST.get("artist_id")
        album.artist = get_object_or_404(Artist, pk=artist_id)
        album.release_Year = request.POST.get("release_Year") or None
        album.is_Concept_Album = request.POST.get("is_Concept_Album") == "on"
        album.save()
        messages.success(request, f'Album "{album.title}" updated.')
        return redirect("album_detail", pk=album.pk)

    # GET – show form with existing data
    return render(request, "music_library/album_form.html", {"album": album})

''' def album_detail(request, pk):
    """
    Show one album and its tracks.
    """
    album = get_object_or_404(
        Album.objects.select_related('artist').prefetch_related('Tracks'),
        pk=pk
    )
    context = {
        "album": album,
        "tracks": album.Tracks.all().order_by('track_Number'),
    }
    return render(request, "music_library/album_detail.html", context)
'''

def album_detail(request, pk):
    """
    Show one album and its tracks.
    Also allows creating a new track.
    """
    album = get_object_or_404(
        Album.objects.select_related('artist').prefetch_related('Tracks'),
        pk=pk
    )

    # Handle form submission to create a new track
    if request.method == "POST":
        title = request.POST.get("title")
        track_number = request.POST.get("track_Number")
        duration_seconds = request.POST.get("duration_Seconds")

        Track.objects.create(
            album=album,
            title=title,
            track_Number=track_number,
            duration_Seconds=duration_seconds
        )

        return redirect("album_detail", pk=album.pk)

    context = {
        "album": album,
        "tracks": album.Tracks.all().order_by("track_Number"),
    }

    return render(request, "music_library/album_detail.html", context)


def album_delete(request, pk):
    """
    Delete an album, with confirmation page.
    """
    album = get_object_or_404(Album, pk=pk)

    if request.method == "POST":
        title = album.title
        album.delete()
        messages.success(request, f'Album "{title}" deleted.')
        return redirect("album_list")

    # GET – show confirmation
    return render(request, "music_library/album_confirm_delete.html", {"album": album})


def artist_list(request):
    """
    Display all artists with links to their detail pages.
    """
    artists = Artist.objects.all().order_by("name")

    context = {
        "artists": artists
    }

    return render(request, "music_library/artist_list.html", context)


def artist_detail(request, pk):
    """
    Show artist details including genres and albums.
    """
    artist = get_object_or_404(
        Artist.objects.prefetch_related("Albums", "genre"),
        pk=pk
    )

    context = {
        "artist": artist,
        "genres": artist.genre.all(),
        "albums": artist.Albums.all().order_by("title")
    }

    return render(request, "music_library/artist_detail.html", context)