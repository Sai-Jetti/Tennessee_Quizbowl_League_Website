from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .password_reset import CustomPasswordResetView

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
    path("sign_out/", views.sign_out, name="sign_out"),
    path("coach_dashboard/", views.coach_dashboard, name="coach_dashboard"),
    path("admin_dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("coach_add_school/", views.coach_add_school, name="coach_add_school"),
    path("coach_add_team/", views.coach_add_team, name="coach_add_team"),
    path("add_tournament/", views.add_tournament, name="add_tournament"),
    path("add_news/", views.add_news, name="add_news"),
    path(
        "password-reset/",
        CustomPasswordResetView.as_view(),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="password_reset_done.html",
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="password_reset_confirm.html",
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="password_reset_complete.html",
        ),
        name="password_reset_complete",
    ),
]
