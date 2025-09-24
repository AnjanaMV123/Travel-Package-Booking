from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    client=models.CharField(max_length=40)

class booking(models.Model):
    bid=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=30)
    destination=models.CharField(max_length=40)
    # duration=models.CharField(max_length=30)
    depart_date=models.DateField()
    suggestions=models.TextField()
    # return_date=models.DateField()

class Clientreg(models.Model):
    cid=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=30)
    email=models.EmailField()
    username=models.CharField(max_length=30)
    
class Package(models.Model):
    name=models.CharField(max_length=30)
    description=models.TextField()
    price=models.IntegerField()
    image=models.ImageField(upload_to="profile")
    