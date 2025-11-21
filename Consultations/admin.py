from django.contrib import admin

from .models import Consultation
# Register your models here.
new_var = Consultation
@admin.register(new_var)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ['Ordonance']
	