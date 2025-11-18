from django import forms
from .models import Autor, Libro

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = '__all__'

class LibroForm(forms.ModelForm):
    fecha_publicacion = forms.DateField(
        input_formats=['%Y-%m-%d'],  # formato esperado: AAAA-MM-DD
        widget=forms.DateInput(attrs={
            'type': 'text',  # editable como texto
            'placeholder': 'Formato: AAAA-MM-DD',  # hint de fondo
        })
    )

    class Meta:
        model = Libro
        fields = '__all__'
