from django.db import models

class Carro(models.Model):

    brand = models.CharField(max_length=30)
    fuel = models.CharField(max_length=15)
    year_model = models.CharField(max_length=30)
    vehicle_type = models.CharField(max_length=11)
    brand_id = models.IntegerField(max_length=4)
    model = models.CharField(max_length=50)
    model_id = models.IntegerField(max_length=10)
    price = models.FloatField(max_length=20)

    def __str__(self):
        return f"{self.brand} + {self.model} + {self.year_model}"
    