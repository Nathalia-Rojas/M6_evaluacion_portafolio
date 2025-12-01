from django import forms
from .models import Autor, Libro # Asegúrate de que tus modelos están aquí

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        # Añade aquí todos los campos de tu modelo Autor
        fields = ('nombre', 'nacionalidad') 

class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        # Añade aquí todos los campos de tu modelo Libro
        fields = ('titulo', 'autor', 'precio', 'stock')