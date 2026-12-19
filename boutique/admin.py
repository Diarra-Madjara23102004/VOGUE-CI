from django.contrib import admin
from .models import Produit, Commande, Livraison, Paiement, Preoccupation

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prix', 'stock')

@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
  list_display = ('nom_client', 'numero_client', 'nom_robe', 'taille', 'couleur', 'zone', 'prix', 'montant_total', 'premiere_fois', 'a_fait_depot')
@admin.register(Livraison)
class LivraisonAdmin(admin.ModelAdmin):
    list_display = ('commande', 'zone', 'ville_livraison', 'prix_expedition')

@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ('commande', 'mode_paiement', 'a_fait_depot', 'montant_total')

@admin.register(Preoccupation)
class PreoccupationAdmin(admin.ModelAdmin):
    list_display = ('autres_choix', 'occasion', 'contact', 'date_envoi')