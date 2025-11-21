from django import forms
from .models import Consultation


class ConsultationForm(forms.ModelForm):

    class Meta:
        model = Consultation
        fields = '__all__'
        labels = {
            'id': 'id',
            'Ordonance': 'Ordonance',
            'DateMedication': 'DateMedication',
            'DateProRDV': 'DateProRDV',
            'NomMedecin': 'NomMedecin',
        }


        widgets = {
            'Ordonance': forms.TextInput(attrs={'class': 'form-control'}),
            'DateMedication': forms.DateInput(attrs={'class': 'form-control'}),
            'DateProRDV': forms.DateInput(attrs={'class': 'form-control'}),
            'NomMedecin': forms.TextInput(attrs={'class': 'form-control'}),
        }