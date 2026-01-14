from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def product1(request):
    return HttpResponse("Olma")
def product2(request):
    return HttpResponse("Banan")