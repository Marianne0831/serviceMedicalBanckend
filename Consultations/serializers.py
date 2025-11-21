from rest_framework import serializers
from .models import Consultation
from Patients.models import Patient

class ConsultationSerializer(serializers.ModelSerializer):
    # Ajouter ces lignes pour afficher les infos du patient
    patient_nom = serializers.CharField(source='patient.Nom', read_only=True)
    patient_prenom = serializers.CharField(source='patient.Prenom', read_only=True)
    patient_id = serializers.IntegerField(source='patient.id', read_only=True)
    
    class Meta:
        model = Consultation
        fields = ['id', 'patient', 'patient_id', 'patient_nom', 'patient_prenom', 
                  'Ordonance', 'DateMedication', 'DateProRDV', 'NomMedecin']