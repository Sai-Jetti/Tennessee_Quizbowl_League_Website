from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, user_passes_test
# Create your views here.


def home(request):
    return render(request, 'index.html')

def tournaments(request):
    return render(request, 'tournaments.html')

def sign_up(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = request.POST.get('first_name', '').strip()
            user.last_name = request.POST.get('last_name', '').strip()
            user.email = request.POST.get('email', '').strip()
            user.save()
            login(request, user)
            messages.success(request, 'Account created! Welcome to TNQB.')
            return redirect("home")
        else:
            for error_list in form.errors.values():
                for error in error_list:
                    messages.error(request, error)
    else:
        form = UserCreationForm()
    return render(request, 'sign_up.html', {"form":form})

def sign_in(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            messages.error(request, ('Invalid username or password.'))
            return redirect('sign_in')
    
    else:
        return render(request, 'sign_in.html')

def sign_out(request):
    logout(request)
    messages.success(request, ('You were successfully logged out.'))
    return redirect(home)


def resources(request):
    return render(request, 'resources.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def calander(request):
    return render(request, 'calander.html')

def news(request):
    return render(request, 'news.html')

@login_required
def coach_dashboard(request):
    return render(request, 'coach_dashboard.html' )

@user_passes_test(lambda u: u.is_superuser)
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

def coach_add_school(request):
    return render(request, 'coach_add_school.html')

def coach_add_team(request):
    return render(request, 'coach_add_team.html')

@user_passes_test(lambda u: u.is_superuser)
def add_tournament(request):
    return render(request, 'add_tournament.html')

@user_passes_test(lambda u: u.is_superuser)
def add_news(request):
    return render(request, 'add_news.html')