from django.urls import path
from .views import mensaje_bienvenida, lista_notas
urlpatterns = [
    path('bienvenida/', mensaje_bienvenida, name='bienvenida'),
    path('listado/', lista_notas, name = 'listado')
]
