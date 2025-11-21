from django.urls import path   
from Consultations.views import consultation_Detail_api, consultation_list_api, modifier_Consultation, supprimer_Consultation, vue_Consultation, vue_ajouter_Consultation

urlpatterns = [
path('Consultation/', vue_Consultation, name='consultation'),
path('AjoutConsultation/',vue_ajouter_Consultation, name='AjoutConsultations'),
path('ModifierConsultation/<int:pk>/',modifier_Consultation, name='ModifierConsultations'),
path('SupprimerConsultation/<int:pk>/',supprimer_Consultation, name="SupprimerConsultations"),
path('api/consultations/', consultation_list_api, name='api_consultations'),
path('api/consultations/<int:pk>/', consultation_Detail_api, name='api_Dconsultations')
]