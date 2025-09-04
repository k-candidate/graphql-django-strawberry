from django.db import models

# Create your models here.

class Customer(models.Model):
    username = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    signup_date = models.DateField()
    total_purchases = models.IntegerField()