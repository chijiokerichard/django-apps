from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    city = models.CharField(max_length=100,blank=True,null=True)
    email = models.EmailField(max_length=100,unique=True,blank=False,null=False)
    state = models.CharField(max_length=100,blank=True,null=True)
    address = models.TextField(blank=True,null=True)
    phone = models.IntegerField( blank=True,null=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.username