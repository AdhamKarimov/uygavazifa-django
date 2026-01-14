from django.urls import path
from .views import dorilar,dori_qoldigi

urlpatterns = [
    path('dorilar/', dorilar),
    path('dori_qoldigi/', dori_qoldigi),
]