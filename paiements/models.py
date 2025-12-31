from django.db import models
from django.contrib.auth.models import User
from candidature.models import Candidature

class Paiement(models.Model):
    STATUT_CHOICES = (
        ('en_attente', 'En attente'),
        ('confirme', 'Confirmé'),
        ('rejete', 'Rejeté'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    candidature = models.OneToOneField(
        Candidature,
        on_delete=models.CASCADE,
        related_name='paiement'
    )

    numero = models.CharField(max_length=20)
    reference = models.CharField(max_length=100, unique=True)  # 🔒 anti-fraude
    montant = models.IntegerField(default=1000)

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en_attente'
    )

    date_paiement = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.montant} FCFA"
