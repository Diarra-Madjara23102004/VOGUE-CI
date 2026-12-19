from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Produit, Commande, Livraison, Paiement, Preoccupation
import json

def accueil(request):
    robes = Produit.objects.all()
    return render(request, 'boutique/accueil.html', {'robes': robes})

def robes(request):
    robes = Produit.objects.all()
    return render(request, 'boutique/robes.html', {'robes': robes})

@csrf_exempt
def creer_commande(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        # 1. On cree la COMMANDE
        commande = Commande.objects.create(
            nom_client=data.get('nom', ''),
            numero_client=data.get('numero', ''),
            nom_robe=data.get('robe', ''),
            taille=data.get('taille', ''),
            couleur=data.get('couleur', ''),
            premiere_fois=data.get('premiere_fois', ''),
            a_fait_depot=data.get('a_fait_depot', ''),
            zone=data.get('zone', 'Abidjan'),
            prix=data.get('prix', "0"),
            montant_total=sum(int(p.replace('FCFA','').strip() or 0) for p in str(data.get('prix','0')).split(',')) + (0 if data.get('zone', 'Abidjan') == 'Abidjan' else 3000),
        )

        # 2. On cree la LIVRAISON avec zone et ville

        zone = data.get('zone', 'Abidjan')

        if zone == 'Abidjan':
            prix_expedition = 0
        else:
            prix_expedition = 3000

        Livraison.objects.create(
            commande=commande,
            zone=zone,
            ville_livraison=data.get('ville', ''),
            prix_expedition=prix_expedition,
        )

        # 3. On cree le PAIEMENT
        Paiement.objects.create(
            commande=commande,
            mode_paiement=data.get('mode_paiement', 'Wave'),
            a_fait_depot=data.get('a_fait_depot', ''),
            montant_total=sum(int(p.replace('FCFA','').strip() or 0) for p in str(data.get('prix','0')).split(',')) + (0 if data.get('zone', 'Abidjan') == 'Abidjan' else 3000),
        )

        return JsonResponse({'ok': True, 'message': 'Commande creee'})

    return JsonResponse({'message': 'Methode non autorisee'}, status=400)

@csrf_exempt
def creer_preoccupation(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        Preoccupation.objects.create(
            autres_choix=data.get('autres_choix', ''),
            occasion=data.get('occasion', ''),
            ville=data.get('ville', ''),
            contact=data.get('contact', ''),
        )

        return JsonResponse({'message': 'Preoccupation creee avec succes'})

    return JsonResponse({'message': 'Methode non autorisee'}, status=400)