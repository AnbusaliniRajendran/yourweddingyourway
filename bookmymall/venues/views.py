from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Venue, Service, ServiceBooking, ContactMessage
from django.core.mail import send_mail

def home(request):
    return render(request, 'home.html')


@login_required(login_url='login')
def search(request):
    city = request.GET.get('city')
    date = request.GET.get('date')
    venues = Venue.objects.filter(city__icontains=city) if city else Venue.objects.all()
    return render(request, 'venues/venues_list.html', {'venues': venues, 'date': date})


def venues_page(request):
    venues = Venue.objects.all()
    return render(request, 'venues/venues_list.html', {'venues': venues})


def book_venue(request, venue_id):
    venue = get_object_or_404(Venue, id=venue_id)
    date = request.GET.get('date')  # optional: pre-fill from search
    return render(request, 'venues/book_venue.html', {'venue': venue, 'date': date})


def services(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'services': services})


@login_required(login_url='login')
def book_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    if request.method == "POST":
        date = request.POST.get("date")
        notes = request.POST.get("notes")
        ServiceBooking.objects.create(
            service=service,
            user=request.user,
            date=date,
            notes=notes
        )
        return redirect("services")  # back to services list after booking

    return render(request, "book_service.html", {"service": service})


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )
        return render(request, 'contact.html', {"success": True})

    return render(request, 'contact.html')
