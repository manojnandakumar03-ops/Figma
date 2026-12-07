from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Event, Registration
from .forms import RegistrationForm


def home(request):
    events = Event.objects.filter(available_seats__gt=0).order_by("date")
    return render(request, "registrations/home.html", {"events": events})


def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            if event.available_seats < 1:
                messages.error(request, "Sorry, this event is fully booked.")
            else:
                registration = form.save(commit=False)
                registration.event = event
                registration.save()
                event.available_seats -= 1
                event.save(update_fields=["available_seats"])
                return render(request, "registrations/success.html", {
                    "registration": registration
                })
    else:
        form = RegistrationForm()
    return render(request, "registrations/event_detail.html", {
        "event": event,
        "form": form
    })
