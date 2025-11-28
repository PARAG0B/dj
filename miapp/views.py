from django.shortcuts import render
from django.http import HttpResponse

def anime(request):
    return HttpResponse("Hola mundo")  # Como en la captura de tu guía

def poema(request):
    return render(request, "index.html")
