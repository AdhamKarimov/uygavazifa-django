from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def view_products(request):
    return HttpResponse("Olma")

def product_details(request):
    return HttpResponse("Olma: Tabiy meva")