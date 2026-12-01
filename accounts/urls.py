from django.urls import path
from . import views

urlpatterns = [
    path('', views.home , name='home'),
    path('register/' , views.register, name='register'),
    path('login/' , views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('candidat/',views.candidat_dashboard, name='candidate_dashboard'),
    path('recruteur/',views.recruteur_dashboard,name='recruteur_dashboard'),
]