from django.db import models
from django.contrib.auth.models import User

class Candidature(models.Model):
    STATUT_CHOICES = (
        ('en_attente', 'En attente'),
        ('valide', 'Validée'),
        ('rejete', 'Rejetée'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=150)
    telephone = models.CharField(max_length=20)
    adresse = models.CharField(max_length=200)
    niveau_etude = models.CharField(max_length=100)

    photo = models.ImageField(upload_to='photos/')
    document = models.FileField(upload_to='documents/')

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en_attente'
    )

    date_depot = models.DateTimeField(auto_now_add=True)

    # 🔐 sécurité paiement
    @property
    def paiement_confirme(self):
        try:
            return self.paiement.statut == 'confirme'
        except:
            return False

class ActionLog(models.Model):
    admin = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=200)
    date_action = models.DateTimeField(auto_now_add=True)
