from django.contrib.auth.models import AbstractUser
from django.db import models

class Utilisateur(AbstractUser):
    telephone=models.CharField(max_length=20,blank=True)
    ROLE_CHOICES=[('RECRUTEUR','Recruteur'),
                  ('CANDIDAT','Candidat')]

    role=models.CharField(max_length=20,choices=ROLE_CHOICES)
