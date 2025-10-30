from django.db import models

# Create your models here.
class foods(models.Model):
    foodname=models.CharField(max_length=100)
    category=models.CharField(max_length=100)
    foodprice=models.IntegerField()
    foodoffer=models.CharField(max_length=100)
    hotelname=models.CharField(max_length=100)
    foodtype=models.CharField(max_length=100)

    def __str__(self):
        return self.foodname