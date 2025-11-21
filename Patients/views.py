from django.shortcuts import redirect, render
from Patients.forms import PatientForm
from .models import Patient
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import PatientSerializer
from rest_framework import status



def indexx(request):
  return render(request, "indexx.html")

def vue_Patient(request):
    Patients = Patient.objects.all()
    context = {'LPatients': Patients}
    return render(request, 'Patients.html', context)


def vue_ajouter_Patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('patients')  
    else:      
      form = PatientForm()
    return render(request, 'ajouterPatient.html', {'form': form})



def modifier_Patient(request, pk):
    patient  = Patient.objects.get(id=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('patients')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'modifierPatient.html', {'form': form})



def supprimer_Patient(request, pk):
    patient  = Patient.objects.get(id=pk)
    if request.method == 'POST':
         patient.delete()
         return redirect('patients')
    return render(request, 'supprimerPatient.html', {'patient': patient})



@api_view(['GET', 'POST'])
def patient_list_api(request):
    if request.method == 'GET':
        patients = Patient.objects.all()
        serializer = PatientSerializer(patients, many=True, context={'request': request})
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'DELETE'])
def patient_Detail_api(request,pk):
    try:
        patient = Patient.objects.get(id=pk)
    except Patient.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'PUT':
        serializer = PatientSerializer(patient, data=request.data,context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        patient.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


 

