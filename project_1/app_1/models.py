from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=255)
    shop_name = models.CharField(max_length=255)
    description = models.TextField()
    


    def __str__(self):
        return self.name


class Car(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()

    def __str__(self):
        return self.brand + " " + self.model + " (" + str(self.year) + ")"