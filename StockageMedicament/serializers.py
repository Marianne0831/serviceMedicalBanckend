from rest_framework import serializers
from .models import StockageMedicament

class StockageMedicamentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockageMedicament
        fields = '__all__' 
