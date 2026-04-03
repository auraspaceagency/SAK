from django.contrib import admin
from .models import Candidate

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'gender', 'is_active')
    list_filter = ('gender', 'is_active')
    actions = ['approve_candidates']

    def approve_candidates(self, request, queryset):
        queryset.update(is_active=True)
