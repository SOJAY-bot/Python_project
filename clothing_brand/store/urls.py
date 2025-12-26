from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products, name='products'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('products/caps/', views.caps, name='caps'),
    path('products/hoodies/', views.hoodies, name='hoodies'),
    path('products/shirts/', views.shirts, name='shirts'),
    path('products/jackets/', views.jackets, name='jackets'),
]
