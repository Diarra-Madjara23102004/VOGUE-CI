from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('creer-commande/', views.creer_commande, name='creer_commande'),
    path('creer-preoccupation/', views.creer_preoccupation, name='creer_preoccupation'),
]