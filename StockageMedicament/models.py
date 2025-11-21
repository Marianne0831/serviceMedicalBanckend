from django.db import models

class StockageMedicament(models.Model):
   DateFabrication = models.DateField()
   DatePeremptiom = models.DateField()
   libelle = models.CharField()
   Indication = models.TextField()

def __str__(self):
    return f"{self.DateFabrication} {self.DatePeremptiom}"