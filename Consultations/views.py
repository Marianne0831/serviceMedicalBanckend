from django.shortcuts import redirect, render
from Consultations.forms import ConsultationForm
from .models import Consultation
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import  ConsultationSerializer
from rest_framework import status



def vue_Consultation(request):
    consultation = Consultation.objects.all()
    context = {'LConsultation': consultation}
    return render(request, 'Consultation.html', context)

def vue_ajouter_Consultation(request):
    if request.method == 'POST':
        form = ConsultationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('consultation')  
    else:      
      form = ConsultationForm()
    return render(request, 'ajouterConsultation.html', {'form': form})



def modifier_Consultation(request, pk):
    consultation = Consultation.objects.get(id=pk)
    if request.method == 'POST':
        form = ConsultationForm(request.POST, instance=consultation)
        if form.is_valid():
            form.save()
            return redirect('consultation')
    else:
        form = ConsultationForm(instance=consultation)
    return render(request, 'modifierConsultation.html', {'form': form})



def supprimer_Consultation(request, pk):
    consultation = Consultation.objects.get(id=pk)
    if request.method == 'POST':
         consultation.delete()
         return redirect('consultation')
    return render(request, 'supprimerConsultation.html', {'consultation': consultation})


@api_view(['GET', 'POST'])
def consultation_list_api(request):
    if request.method == 'GET':
        consultations = Consultation.objects.all()
        serializer = ConsultationSerializer(consultations, many=True, context={'request': request})
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ConsultationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'DELETE'])
def consultation_Detail_api(request,pk):
    try:
        consultation = Consultation.objects.get(id=pk)
    except Consultation.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'PUT':
        serializer = ConsultationSerializer(consultation, data=request.data,context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        consultation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)