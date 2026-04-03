from django.conf import settings
from django.db import models

class Candidate(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)

    dob = models.DateField()
    birth_time = models.TimeField(null=True, blank=True)
    birth_place = models.CharField(max_length=100, null=True, blank=True)

    height = models.CharField(max_length=10, null=True, blank=True)
    weight = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=20)

    education = models.CharField(max_length=200, null=True, blank=True)
    profession = models.CharField(max_length=200, null=True, blank=True)
    income = models.CharField(max_length=100, null=True, blank=True)
    marital_status = models.CharField(max_length=50, null=True, blank=True)
    expectations = models.TextField(null=True, blank=True)
    profile_photo = models.ImageField(upload_to='profiles/', null=True, blank=True)

    # 🔹 NEW FIELDS (Requested)
    gotra = models.CharField("गोत्र", max_length=100, null=True, blank=True)
    blood_group = models.CharField("रक्त गट", max_length=5, null=True, blank=True)
    varna = models.CharField("वर्ण", max_length=50, null=True, blank=True)
    disability = models.BooleanField("अपंगत्व आहे का?", null=True, blank=True)
    disability_details = models.CharField("अपंगत्व तपशील", max_length=200, null=True, blank=True)
    aadhaar_number = models.CharField("आधार क्रमांक", max_length=12, null=True, blank=True)
    pan_number = models.CharField("PAN नंबर", max_length=10, null=True, blank=True)

    is_active = models.BooleanField(default=False)  # ADMIN APPROVAL
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
