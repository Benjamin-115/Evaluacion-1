from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def mensaje_bienvenida(request):
    return HttpResponse('Bienvenido al sistema de registro de notas.')
def lista_notas(request):
    lista = {'estudiante': 'Camila Soto','curso': 'Matematicas','notas': [6.0, 5.5, 4.8, 6.2],'tiene_beca': True}
    return render(request, 'notas/index.html', lista)