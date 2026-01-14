from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def xodim1(request):
    return HttpResponse("sotuvchi \t Valiyev Ali")

def xodim2(request):
    return HttpResponse("xisobchi \t Aliyev Vali")