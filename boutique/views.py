from django.shortcuts import render
from .models import Produit
# Page d'accueil VOGUE-CI

def accueil(request):
    robes = Produit.objects.all().order_by('-id')[:20]  # Les 20 dernières enregistrées
    return render(request, 'boutique/accueil.html', {'robes': robes})
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Commande

@csrf_exempt
def creer_commande(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        # On crée une ligne pour chaque robe dans le panier
        for item in data.get('articles', []):
            Commande.objects.create(
                nom_client = data.get('nom'),
                numero_client = data.get('numero'),
                ville_livraison = data.get('ville'),
                premiere_fois = data.get('premiere_fois'),
                robe = item.get('nom'),
                taille = item.get('taille'),
            )
        return JsonResponse({'ok': True})
    return JsonResponse({'ok': False})