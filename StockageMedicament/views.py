from django.shortcuts import redirect, render
from StockageMedicament.forms import StockageMedicamentForm
from StockageMedicament.models import StockageMedicament
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StockageMedicamentSerializer
from rest_framework import status


def vue_StockageMed(request):
    Stockage = StockageMedicament.objects.all()
    context = {'LStockage': Stockage}
    return render(request, 'StockageMed.html', context)


def vue_ajouter_Stockage(request):
    if request.method == 'POST':
        form = StockageMedicamentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('stockage')  
    else:      
      form = StockageMedicamentForm()
    return render(request, 'ajouterStockage.html', {'form': form})



def modifier_Stockage(request, pk):
    stockage = StockageMedicament.objects.get(id=pk)
    if request.method == 'POST':
        form = StockageMedicamentForm(request.POST, instance=stockage)
        if form.is_valid():
            form.save()
            return redirect('stockage')
    else:
        form = StockageMedicamentForm(instance=stockage)
    return render(request, 'modifierStockage.html', {'form': form})



def supprimer_Stockage(request, pk):
    stockage = StockageMedicament.objects.get(id=pk)
    if request.method == 'POST':
         stockage.delete()
         return redirect('stockage')
    return render(request, 'supprimerStockage.html', {'stockage': stockage})


@api_view(['GET', 'POST'])
def StockMed_list_api(request):
    if request.method == 'GET':
        stockages = StockageMedicament.objects.all()
        serializer = StockageMedicamentSerializer(stockages, many=True, context={'request': request})
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = StockageMedicamentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'DELETE'])
def StockMed_Detail_api(request,pk):
    try:
        stockage = StockageMedicament.objects.get(id=pk)
    except StockageMedicament.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'PUT':
        serializer = StockageMedicamentSerializer(stockage, data=request.data,context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        stockage.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

