# gestion/views.py (Contenido clave actualizado)
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin # Para proteger las vistas
from .models import Autor, Libro
from .forms import AutorForm, LibroForm # Importar los formularios creados

# ====================================================================
# VISTAS DE LISTADO Y PRINCIPAL
# ====================================================================

class ListaLibrosView(ListView):
    # Ya tenías esta vista, pero la definimos como clase
    model = Libro
    template_name = 'gestion/lista_libros.html'
    context_object_name = 'lista_libros'
    ordering = ['titulo'] # Opcional: ordenar por título

# ====================================================================
# VISTAS CRUD DE AUTOR
# *LoginRequiredMixin* asegura que solo usuarios logueados pueden acceder
# ====================================================================

class AutorCreateView(LoginRequiredMixin, CreateView):
    model = Autor
    form_class = AutorForm
    template_name = 'gestion/form_autor.html'
    success_url = reverse_lazy('lista_libros') # Redirige después de crear

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Registrar Nuevo Autor'
        return context

class AutorUpdateView(LoginRequiredMixin, UpdateView):
    model = Autor
    form_class = AutorForm
    template_name = 'gestion/form_autor.html'
    success_url = reverse_lazy('lista_libros')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar Autor'
        return context

class AutorDeleteView(LoginRequiredMixin, DeleteView):
    model = Autor
    template_name = 'gestion/eliminar_confirmar.html' # Nueva plantilla
    success_url = reverse_lazy('lista_libros')


class LibroCreateView(LoginRequiredMixin, CreateView):
    model = Libro
    form_class = LibroForm
    template_name = 'gestion/form_libro.html' # Nueva plantilla
    success_url = reverse_lazy('lista_libros')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Registrar Nuevo Libro'
        return context

class LibroUpdateView(LoginRequiredMixin, UpdateView):
    model = Libro
    form_class = LibroForm
    template_name = 'gestion/form_libro.html'
    success_url = reverse_lazy('lista_libros')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar Libro'
        return context

class LibroDeleteView(LoginRequiredMixin, DeleteView):
    model = Libro
    template_name = 'gestion/eliminar_confirmar.html'
    success_url = reverse_lazy('lista_libros')