from django.db import models
from user.models import Profile

# Create your models here.

class Account(models.Model):
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE)
