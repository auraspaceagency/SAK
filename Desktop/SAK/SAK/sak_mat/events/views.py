from django.shortcuts import render
from .models import Event

def event_list(request):
    events = Event.objects.filter(is_active=True).order_by("event_date")
    return render(request, "events/event_list.html", {
        "events": events
    })
