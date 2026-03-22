from django.db import models

class Carro(models.Model):

    brand = models.CharField(max_length=30)
    fuel = models.CharField(max_length=15)
    year_model = models.CharField(max_length=30)
    vehicle_type = models.CharField(max_length=11)
    brand_id = models.IntegerField()
    model = models.CharField(max_length=50)
    model_id = models.IntegerField()
    price = models.FloatField()

    def __str__(self):
        return f"{self.brand} + {self.model} + {self.year_model}"


class Comprador(models.Model):
    carro = models.OneToOneField(Carro, on_delete=models.CASCADE, related_name='comprador')
    nome = models.CharField(max_length=120)
    data_nascimento = models.DateField()
    idade = models.PositiveIntegerField()
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nome} ({self.carro})"
    