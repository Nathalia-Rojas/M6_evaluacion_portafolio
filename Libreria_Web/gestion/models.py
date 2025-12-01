# gestion/models.py
from django.db import models

class Autor(models.Model):
    """Modelo para representar a los autores de los libros."""
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=50, blank=True, null=True)
    
    def __str__(self):
        return self.nombre

class Libro(models.Model):
    """Modelo para el catálogo de libros."""
    titulo = models.CharField(max_length=150)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    # Clave Foránea (FK): Un Autor tiene muchos Libros (Requisito de DB)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE) 
    
    def __str__(self):
        return self.titulo