from django.urls import path
from .views import xodim1,xodim2

urlpatterns = [
    path('xodim1/',xodim1),
    path('xodim2/',xodim2),
]