from django.contrib import admin
from .models import Matricula

@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'curso', 'data')
    search_fields = ('nome', 'curso')
    list_filter = ('curso',)
