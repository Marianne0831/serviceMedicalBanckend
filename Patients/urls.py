from django.urls import path
from .views import indexx, modifier_Patient,patient_list_api, patient_Detail_api, supprimer_Patient, vue_Patient, vue_ajouter_Patient

urlpatterns = [
    path('', indexx, name="indexx"),
    path('Patient/', vue_Patient, name="patients"),
    path('AjoutPatient/',vue_ajouter_Patient, name='AjoutPatients'),
    path('ModifierPatient/<int:pk>/',modifier_Patient, name='ModifierPatients'),
    path('SupprimerPatient/<int:pk>/',supprimer_Patient, name="SupprimerPatients"),
    path('api/patients/', patient_list_api, name='api_patients'),
    path('api/patients/<int:pk>/', patient_Detail_api, name='api_Dpatients')

]
