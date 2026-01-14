from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def dorilar(request):
    return HttpResponse("dorilar:0")

def dori_qoldigi(request):
    return HttpResponse("dori_qoldigi:0")