from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

def home(request):
    return render(request, 'home.html')

def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')

def login(request):
    return render(request, 'login.html')

def register_candidate(request):
    if request.method == "POST":
        # backend validation (example)
        age = int(request.POST.get("age", 0))
        contact = request.POST.get("contact", "")

        if age < 21:
            return JsonResponse({"success": False, "message": "वय किमान २१ असावे."})

        if len(contact) != 10 or not contact.isdigit():
            return JsonResponse({"success": False, "message": "अवैध मोबाईल नंबर."})

        # ✅ Save later (user + candidate)
        return JsonResponse({
            "success": True,
            "message": "नोंदणी यशस्वी! कृपया प्रशासक मंजुरीची प्रतीक्षा करा."
        })

    return render(request, "register.html")
