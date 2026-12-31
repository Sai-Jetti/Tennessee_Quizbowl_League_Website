from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tournaments/", views.tournaments, name="tournaments"),
    path("calendar/", views.calander, name="calendar"),
    path("news/", views.news, name="news"),
    path("about/", views.about, name="about"),
    path("resources/", views.resources, name="resources"),
    path("contact/", views.contact, name="contact"),
    path("sign-in/", views.sign_in, name="sign_in"),
    path("sign-up/", views.sign_up, name="sign_up"),
    path("sign_out/", views.sign_out, name="sign_out")
]
