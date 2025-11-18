

from django.shortcuts import render, redirect
from .models import Autor, Libro
from .forms import AutorForm, LibroForm

def lista_autores(request):
    autores = Autor.objects.all()
    return render(request, 'core/lista_autores.html', {'autores': autores})

def crear_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_autores')
    return render(request, 'core/form_autor.html', {'form': form})

def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, 'core/lista_libros.html', {'libros': libros})

def crear_libro(request):
    form = LibroForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_libros')
    return render(request, 'core/form_libro.html', {'form': form})
