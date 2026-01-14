from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def view_orders(request):
    return HttpResponse("hozir order yo'q")

def creaate_order(request):
    return HttpResponse("hozir order yarata olmaysiz")