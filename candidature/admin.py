from django.contrib import admin
from .models import Candidature

@admin.register(Candidature)
class CandidatureAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'telephone', 'statut', 'date_depot')
    list_filter = ('statut',)
    search_fields = ('nom', 'prenom', 'telephone')
