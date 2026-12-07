from django.contrib import admin
from .models import Produit

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prix', 'couleur', 'tailles', 'stock')

from .models import Commande

@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('nom_client', 'numero_client', 'ville_livraison', 'robe', 'taille', 'premiere_fois', 'date_commande')
    list_filter = ('date_commande', 'premiere_fois')
    search_fields = ('nom_client', 'robe', 'numero_client')