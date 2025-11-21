from django.db import models

class Patient(models.Model):
  Prenom = models.CharField(max_length=255)
  Nom = models.CharField(max_length=255)
  Adress=models.CharField(max_length=255)
  Numerotel=models.IntegerField()
  tension = models.CharField()
  Poids = models.DecimalField(max_digits=5, decimal_places=2)
  AntecedentMed=models.CharField(max_length=255)
  ServiceAffecte=models.TextField()

  def __str__(self):
        return f"{self.Prenom} {self.Nom}"



