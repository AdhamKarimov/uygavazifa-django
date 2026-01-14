from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def bemorlar_royxati(request):
    return HttpResponse("bemorlar_royxati; hozircha malimot yo'q")

def bemorlar_malumoti(request):
    return HttpResponse("bemorlar_malumoti; hozircha malumot yo'q")