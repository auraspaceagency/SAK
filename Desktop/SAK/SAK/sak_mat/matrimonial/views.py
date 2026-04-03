from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Candidate
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .utils import transliterate_to_marathi

User = get_user_model()

# @login_required
def complete_profile(request):

    candidate = None  # IMPORTANT

     # ONLY try fetching candidate if user is logged in
    if request.user.is_authenticated:
        candidate = Candidate.objects.filter(user=request.user).first()
    # candidate = Candidate.objects.get(user=request.user)

        if request.method == "POST":
            candidate.birth_place = request.POST.get("birth_place")
            candidate.height = request.POST.get("height")
            candidate.weight = request.POST.get("weight")
            candidate.education = request.POST.get("education")
            candidate.profession = request.POST.get("profession")
            candidate.income = request.POST.get("income")
            candidate.marital_status = request.POST.get("marital_status")
            candidate.expectations = request.POST.get("expectations")

            # 🔤 Transliterate to Marathi
            candidate.birth_place = transliterate_to_marathi(request.POST.get("birth_place"))
            candidate.education = transliterate_to_marathi(request.POST.get("education"))
            candidate.profession = transliterate_to_marathi(request.POST.get("profession"))
            candidate.expectations = transliterate_to_marathi(request.POST.get("expectations"))

            if request.FILES.get("profile_photo"):
                candidate.profile_photo = request.FILES.get("profile_photo")

            candidate.save()
            return redirect("/")

    return render(request, "matrimonial/complete_profile.html", {
        "candidate": candidate
    })

def find_partners(request):
    return render(request, "matrimonial/find_partners.html")

@csrf_exempt
def register_candidate(request):
    if request.method == "POST":

        first_name_en = request.POST.get("first_name")
        middle_name_en = request.POST.get("middle_name", "")
        last_name_en = request.POST.get("last_name")

        # 🔤 Transliterate to Marathi
        first_name = transliterate_to_marathi(first_name_en)
        middle_name = transliterate_to_marathi(middle_name_en)
        last_name = transliterate_to_marathi(last_name_en)

        birthdate = request.POST.get("birthdate")
        age = request.POST.get("age")
        gender = request.POST.get("gender")
        contact = request.POST.get("contact")
        email = request.POST.get("email")

        # 🔴 Email already exists
        if User.objects.filter(username=email).exists():
            return JsonResponse({
                "success": False,
                "message": "हा ई-मेल आधीच नोंदणीकृत आहे."
            })

        # ✅ Create user WITHOUT password
        user = User.objects.create(
            username=email,
            email=email,
            is_active=False   # 🔒 admin approval required
        )

        user.set_unusable_password()  # 🚫 no password yet
        user.save()

        # ✅ Create candidate profile
        Candidate.objects.create(
            user=user,
            first_name=first_name,
            last_name=last_name,
            father_name=middle_name,
            dob=birthdate,
            gender=gender,
            is_active=False
        )

        return JsonResponse({
            "success": True,
            "message": "नोंदणी यशस्वी! प्रशासक मंजुरीनंतर लॉगिन उपलब्ध होईल."
        })

    return JsonResponse({
        "success": False,
        "message": "Invalid request"
    })


def candidate_list(request):
    candidates = Candidate.objects.filter(is_active=True)
    return render(request, 'matrimonial/list.html', {'candidates': candidates})
