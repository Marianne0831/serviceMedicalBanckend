from django.urls import path   
from StockageMedicament.views import StockMed_Detail_api, StockMed_list_api, modifier_Stockage, supprimer_Stockage, vue_StockageMed, vue_ajouter_Stockage

urlpatterns = [
path('StockageMeds/', vue_StockageMed, name='stockage'),
path('AjoutStockage/',vue_ajouter_Stockage, name='AjoutStockages'),
path('ModifierStockage/<int:pk>/',modifier_Stockage, name='ModifierStockages'),
path('SupprimerStockage/<int:pk>/',supprimer_Stockage, name="SupprimerStockages"),
path('api/StockageMeds/', StockMed_list_api, name='api_StockageMeds'),
path('api/StockageMeds/<int:pk>/', StockMed_Detail_api, name='api_DStockageMeds')

]