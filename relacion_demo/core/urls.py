from django.urls import path
from . import views

urlpatterns = [
    path('autores/', views.lista_autores, name='lista_autores'),
    path('autores/nuevo/', views.crear_autor, name='crear_autor'),
    path('libros/', views.lista_libros, name='lista_libros'),
    path('libros/nuevo/', views.crear_libro, name='crear_libro'),
    path('', views.lista_autores, name='home'),
]
