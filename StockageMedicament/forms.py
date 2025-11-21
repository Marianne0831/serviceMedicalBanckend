from django import forms
from .models import StockageMedicament


class StockageMedicamentForm(forms.ModelForm):

    class Meta:
        model = StockageMedicament
        fields = '__all__'
        labels = {
            'id': 'id',
            'DateFabrication': 'DateFabrication',
            'DatePeremptiom': 'DatePeremptiom',
            'libelle': 'libelle',
            'Indication': 'Indication',
        }

        widgets = {
            'libelle': forms.TextInput(attrs={'class': 'form-control'}),
            'DateFabrication': forms.DateInput(attrs={'class': 'form-control'}),
            'DatePeremptiom': forms.DateInput(attrs={'class': 'form-control'}),
            'Indication': forms.TextInput(attrs={'class': 'form-control'}),
        }