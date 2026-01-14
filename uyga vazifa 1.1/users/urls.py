from django.urls import path
from .views import view_ali,view_vali

urlpatterns = [
    path('view_ali/', view_ali),
    path('view_vali/', view_vali),
]