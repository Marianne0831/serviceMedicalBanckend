from django.contrib import admin

from StockageMedicament.models import StockageMedicament


@admin.register(StockageMedicament)
class StockageMedicamentAdmin(admin.ModelAdmin):
    list_display = ['DateFabrication']
