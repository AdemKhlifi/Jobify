from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Utilisateur

def register(request):
    if request.method == 'POST' : 
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        telephone=request.POST['telephone']
        role=request.POST['role']

        if Utilisateur.objects.filter(username=username).exists() :
            messages.error(request, "Ce nom d'utilisateur existe déjà. Veuillez en choisir un autre.")
            return redirect('register')
        
        user=Utilisateur.objects.create_user(
            username=username,
            email=email,
            password=password,
            telephone=telephone,
            role=role
        )

        messages.success(request, 'Votre compte a été créé avec succès !')
        return redirect('register')

    return render(request, 'accounts/register.html')

def login_view(request) : 
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(request, username=username,password=password)

        if user is not None : 
            auth_login(request, user)
            messages.success(request, "Connexion réussie !")

            if user.role =='CANDIDAT' : 
                return redirect('candidate_dashboard')
            elif user.role == 'RECRUTEUR' : 
                return redirect('recruteur_dashboard')
        else : 
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
            return redirect('register')

    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, "vous avez été déconnecté avec succès.")
    return redirect('home')

@login_required(login_url='login')
def home(request):
    return render(request, 'accounts/home.html')

@login_required(login_url='login')
def candidat_dashboard(request):
    if(request.user.role !='CANDIDAT'):
        messages.error(request, "Vous n'avez pas la permission d'accéder à cette page.")
        return redirect('home')
    return render(request, 'accounts/candidat_dashboard.html')

def recruteur_dashboard(request):
    if(request.user.role != 'RECRUTEUR') : 
        messages.error(request, "Vous n'avez pas la permission d'accéder à cette page.")
        return redirect('home')
    return render(request, 'accounts/recruteur_dashboard.html')