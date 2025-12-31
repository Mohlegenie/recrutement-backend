from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from .models import Candidature
from .forms import CandidatureForm

@login_required
def deposer_candidature(request):
    if Candidature.objects.filter(user=request.user).exists():
        return render(request, 'candidature/deja_depose.html')

    if request.method == 'POST':
        form = CandidatureForm(request.POST, request.FILES)
        if form.is_valid():
            candidature = form.save(commit=False)
            candidature.user = request.user
            candidature.save()
            return render(request, 'candidature/succes.html')
    else:
        form = CandidatureForm()

    return render(request, 'candidature/deposer.html', {'form': form})


@staff_member_required
def dashboard_admin(request):
    candidatures = Candidature.objects.all().order_by('-date_depot')
    return render(request, 'dashboard/admin.html', {
        'candidatures': candidatures
    })


@staff_member_required
def changer_statut(request, id, statut):
    candidature = get_object_or_404(Candidature, id=id)

    # 🔒 BLOQUAGE SÉCURITÉ
    if not candidature.paiement_confirme:
        return redirect('dashboard_admin')

    candidature.statut = statut
    candidature.save()
    return redirect('dashboard_admin')


@login_required
def statut_candidature(request):
    candidature = get_object_or_404(Candidature, user=request.user)
    return render(request, 'candidature/statut.html', {
        'candidature': candidature
    })
