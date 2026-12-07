from django.db import models

class Produit(models.Model):
    nom = models.CharField(max_length=100)
    prix = models.IntegerField()
    image = models.ImageField(upload_to='produits/', blank=True, null=True)
    couleur = models.CharField(max_length=50, blank=True)
    tailles = models.CharField(max_length=100, blank=True)
    stock = models.IntegerField(default=0, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def get_liste_tailles(self):
        if self.tailles:
            return [t.strip() for t in self.tailles.split(',')]
        return []

class Commande(models.Model):
    nom_client = models.CharField(max_length=100)
    numero_client = models.CharField(max_length=50)
    ville_livraison = models.CharField(max_length=100)
    premiere_fois = models.CharField(max_length=100, default="Oui")
    robe = models.CharField(max_length=200)
    taille = models.CharField(max_length=20)
    date_commande = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom_client} - {self.robe} ({self.taille})"