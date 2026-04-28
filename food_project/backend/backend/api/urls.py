from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('login/', views.login),
    path('add/', views.add_food),
    path('food/', views.get_food),
    path('pickup/', views.pickup),
]