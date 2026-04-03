from django.urls import path
from .views import home, register_candidate, contact, about, login
from .views import register_candidate


urlpatterns = [
    path('', home, name='home'),
    path("register/", register_candidate, name="register"),
    path("contact/", contact, name="contact"),
    path("about/", about, name="about"),
    path("login/", login, name="login"),


]
