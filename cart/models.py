from django.db import models

# Create your models here.

class addcart(models.Model):
    foodname=models.CharField(max_length=100)
    foodprice=models.IntegerField()
    quantity=models.CharField(max_length=100)

    def __str__(self):
        return self.foodname