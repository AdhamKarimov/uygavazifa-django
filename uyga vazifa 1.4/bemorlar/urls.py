from django.urls import path
from .views import bemorlar_royxati,bemorlar_malumoti
urlpatterns = [
    path('bemorlar_royxati/', bemorlar_royxati),
    path('bemorlar_malumoti/', bemorlar_malumoti),
]