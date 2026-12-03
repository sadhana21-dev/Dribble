from django.shortcuts import render

def home(request):
    return render(request, 'shots/home.html')