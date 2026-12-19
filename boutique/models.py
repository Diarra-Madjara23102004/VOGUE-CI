from django.db import models

class Produit(models.Model):
    nom = models.CharField(max_length=100)
    prix = models.IntegerField()
    image = models.ImageField(upload_to='produits/', blank=True, null=True)
    couleur = models.CharField(max_length=50, blank=True, null=True)
    tailles = models.CharField(max_length=100, blank=True, null=True)
    stock = models.IntegerField(default=0)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nom

class Commande(models.Model):
    nom_client = models.CharField(max_length=100)
    numero_client = models.CharField(max_length=20)
    nom_robe = models.CharField(max_length=100)
    taille = models.CharField(max_length=20)
    couleur = models.CharField(max_length=50)
    zone = models.CharField(max_length=100, default="Abidjan")
    prix = models.CharField(max_length=100, default="", blank=True)
    montant_total = models.IntegerField(default=0)
    date_commande = models.DateTimeField(auto_now_add=True)
    premiere_fois = models.CharField(max_length=100, default='')
    a_fait_depot = models.CharField(max_length=100, default="", blank=True)

    def __str__(self):
        return f"{self.nom_client} - {self.nom_robe}"

class Livraison(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE)
    zone = models.CharField(max_length=100, default='Abidjan')
    ville_livraison = models.CharField(max_length=100)
    prix_expedition = models.IntegerField(default=0)

    def __str__(self):
        return f"Livraison {self.ville_livraison}"

class Paiement(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE)
    mode_paiement = models.CharField(max_length=100, default='Wave')
    a_fait_depot = models.CharField(max_length=100, default='')
    montant_total = models.IntegerField(default=0)

    def __str__(self):
        return f"Paiement {self.mode_paiement}"

class Preoccupation(models.Model):
    autres_choix = models.CharField(max_length=100, blank=True, null=True)
    occasion = models.CharField(max_length=100, blank=True, null=True)
    ville = models.CharField(max_length=100, blank=True, null=True)
    contact = models.CharField(max_length=200)
    date_envoi = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.autres_choix} - {self.contact}"