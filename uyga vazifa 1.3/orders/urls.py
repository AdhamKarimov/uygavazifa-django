from django.urls import path
from .views import view_orders,creaate_order
urlpatterns = [
    path('view_orders/',view_orders),
    path('create_order/',creaate_order),
]