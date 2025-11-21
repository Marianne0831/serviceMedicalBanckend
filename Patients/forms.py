from django import forms
from .models import Patient


class PatientForm(forms.ModelForm):

    class Meta:
        model = Patient
        fields = '__all__'
        labels = {
            'id': 'id',
            'Prenom': 'Prenom',
            'Nom': 'Nom',
            'Adress': 'Adress',
            'Numerotel': 'Numerotel',
            'tension': 'tension',
            'Poids': 'Poids',
            'AntecedentMed': 'AntecedentMed',
            'ServiceAffecte': 'ServiceAffecte',

        }
        widgets = {
            'Prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'Nom': forms.TextInput(attrs={'class': 'form-control'}),
            'Adress': forms.TextInput(attrs={'class': 'form-control'}),
            'NumeroTel': forms.NumberInput(attrs={'class': 'form-control'}),
            'tension': forms.TextInput(attrs={'class': 'form-control'}),
            'Poids': forms.NumberInput(attrs={'class': 'form-control'}),
            'AntecedentMed': forms.TextInput(attrs={'class': 'form-control'}),
            'ServiceAffecte': forms.Textarea(attrs={'class': 'form-control'}),
        }