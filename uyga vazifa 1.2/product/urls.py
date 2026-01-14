from django.urls import path
from .views import product1,product2

urlpatterns = [
    path('product1/',product1),
    path('product2/',product2),
]