from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
#from .models import Project, Service
#from .forms import ContactForm


def home(request):
    """Homepage view"""
    projects = Project.objects.order_by('-created_at')[:3]  # Latest 3 projects
    return render(request, 'website/home.html', {
        'projects': projects
    })


def about(request):
    """About page view"""
    return render(request, 'website/about.html')


def projects(request):
    """All projects view"""
    projects = Project.objects.all().order_by('-created_at')
    return render(request, 'website/projects.html', {
        'projects': projects
    })


def project_detail(request, slug):
    """Single project detail view"""
    project = Project.objects.get(slug=slug)
    return render(request, 'website/project_detail.html', {
        'project': project
    })


def services(request):
    """Services page view"""
    services = Service.objects.all()
    return render(request, 'website/services.html', {
        'services': services
    })


def contact(request):
    """Contact form view"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            send_mail(
                subject=f"New Contact Message from {name}",
                message=message,
                from_email=email,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
            )

            return render(request, 'website/contact_success.html')

    else:
        form = ContactForm()

    return render(request, 'website/contact.html', {
        'form': form
    })