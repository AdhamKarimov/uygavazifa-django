from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def  view_vali(request):
    return HttpResponse("Aliyev Vali")

def view_ali(request):
    return HttpResponse("Valiyev Ali")