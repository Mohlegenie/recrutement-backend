from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import PaiementForm
from .models import Paiement
from candidature.models import Candidature

@login_required
def payer_candidature(request):
    candidature = Candidature.objects.get(user=request.user)

    if Paiement.objects.filter(candidature=candidature).exists():
        return render(request, 'paiements/deja_paye.html')

    if request.method == 'POST':
        form = PaiementForm(request.POST)
        if form.is_valid():
            paiement = form.save(commit=False)
            paiement.user = request.user
            paiement.candidature = candidature
            paiement.save()
            return render(request, 'paiements/attente.html')
    else:
        form = PaiementForm()

    return render(request, 'paiements/payer.html', {
        'form': form,
        'montant': 1000
    })
