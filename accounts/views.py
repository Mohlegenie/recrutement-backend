from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Nom d'utilisateur déjà utilisé")
            return redirect('register')

        User.objects.create_user(
            username=username,
            password=password
        )
        messages.success(request, "Compte créé avec succès")
        return redirect('login')

    return render(request, 'accounts/register.html')



def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('deposer_candidature')  # 🔥 redirection sûre
        else:
            return render(request, 'accounts/login.html', {
                'error': "Nom d'utilisateur ou mot de passe incorrect"
            })

    return render(request, 'accounts/login.html')


def logout_user(request):
    logout(request)
    return redirect('login')
