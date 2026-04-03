from django.urls import path
from . import views
# from .views import register_candidate

app_name = 'matrimonial'

urlpatterns = [
    path('', views.candidate_list, name='candidate_list'),
    path("register/", views.register_candidate, name="register_candidate"),
    path("complete-profile/", views.complete_profile, name="complete_profile"),
    path("find_partners/", views.find_partners, name="find_partners"),


]
