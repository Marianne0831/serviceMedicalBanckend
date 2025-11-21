from django.db import models

from Patients.models import Patient

# Create your models here.

class Consultation(models.Model):
    patient = models.ForeignKey(
        Patient,                    
        on_delete=models.CASCADE,  
        related_name='consultations',null=True 
      )
    Ordonance = models.TextField()
    DateMedication = models.DateField()
    DateProRDV = models.DateField()
    NomMedecin = models.CharField(max_length=255)


def __str__(self):
    return f"{self.Ordonance} {self.DateMedication}"