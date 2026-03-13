from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from datetime import datetime
from django.contrib import messages
from .forms import SignUpForm
from django.contrib.auth.decorators import login_required


@login_required
def profile(request):
    return render(request, "core/profile.html")

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created. Please log in.")
            return redirect("login")
    else:
        form = SignUpForm()
    return render(request, "core/signup.html", {"form": form})

def home(request):
    """
    Home page for PostgreSQL Rescue Records.
    """
    now=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return HttpResponse("<h1>PostgreSQL Rescue Records</h1>"
                        f"<p>Welcome! Current server time: {now}.</p>")


def about(request):
    """
    About the company / course.
    """
    html = """
    <h1>About PostgreSQL Rescue Records</h1>
    <p>This is a fictional music label used for our 10-day Django training.</p>
    <p>We will build multiple apps: music library, cafe orders, shop, clinic, and real estate marketplace.</p>
    """
    return HttpResponse(html)

def album_detail(request):
    """
    Simple info page for 'The PostgreSQL Rescue' album.
    """
    html = """
    <h1>The PostgreSQL Rescue – Album</h1>
    <p>Debut concept album used as the central theme for this course.</p>
    <ul>
        <li>Artist: PostgreSQL Rescue All-Stars</li>
        <li>Genre: Tech Rock</li>
        <li>Release: 2026 (training edition)</li>
    </ul>
    <p>Later in the week, this album will appear in the music library and shop apps.</p>
    """
    return HttpResponse(html)

def contact(request):
    return HttpResponse("<h1>Contact</h1><p>Email: training@example.com</p>")

def roadmap(request):
    return HttpResponse(
        "<h1>Platform Roadmap</h1>"
        "<p>Coming soon: music library, cafe orders, shop, clinic, realestate.</p>"
    )
def greet(request, name):
    return HttpResponse(f"<h1>Hello, {name}!</h1><p>Welcome to PostgreSQL Rescue Records.</p>")


def album_create(request):
    if request.method == "POST":
        form = AlbumForm(request.POST)
        if form.is_valid():
            album = form.save()
            messages.success(request, f"Album “{album.title}” created!")
            return redirect("album_detail", pk=album.pk)
    else:
        form = AlbumForm(initial={"release_year": 2026})

    return render(request, "core/album_form.html", {"form": form})

def album_update(request, pk):
    album = get_object_or_404(Album, pk=pk)

    if request.method == "POST":
        form = AlbumForm(request.POST, instance=album)
        if form.is_valid():
            form.save()
            messages.success(request, "Album updated.")
            return redirect("album_detail", pk=album.pk)
    else:
        form = AlbumForm(instance=album)

    return render(request, "core/album_form.html", {"form": form})