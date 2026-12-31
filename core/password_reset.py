from django import forms
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import PasswordResetForm

User = get_user_model()


class UsernameEmailPasswordResetForm(PasswordResetForm):
    username = forms.CharField(max_length=150, required=True)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get("username")
        email = cleaned_data.get("email")

        if username and email:
            exists = User.objects.filter(
                username__iexact=username,
                email__iexact=email,
                is_active=True,
            ).exists()
            if not exists:
                raise forms.ValidationError("Username and email do not match.")

        return cleaned_data

    def get_users(self, email):
        username = self.cleaned_data["username"]
        active_users = User.objects.filter(username__iexact=username, email__iexact=email, is_active=True)
        return (u for u in active_users if u.has_usable_password())


class CustomPasswordResetView(auth_views.PasswordResetView):
    form_class = UsernameEmailPasswordResetForm
    template_name = "password_reset_form.html"

    def form_invalid(self, form):
        for error_list in form.errors.values():
            for error in error_list:
                messages.error(self.request, error)
        return super().form_invalid(form)
