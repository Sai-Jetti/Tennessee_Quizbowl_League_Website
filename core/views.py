from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return render(request, 'index.html')

def tournaments(request):
    return render(request, 'tournaments.html')

def sign_up(request):
    return render(request, 'sign_up.html')

def sign_in(request):
    return render(request, 'sign_in.html')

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


