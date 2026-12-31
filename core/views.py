from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request, 'index.html')

def tournaments(request):
    return render(request, 'tournaments.html')

def sign_up(request):
    return render(request, 'sign_up.html')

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


