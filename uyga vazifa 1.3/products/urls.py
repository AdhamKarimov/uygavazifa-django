from django.urls import path

from .views import view_products,product_details


urlpatterns = [
    path('view_products/',view_products),
    path('product_details/',product_details),
]