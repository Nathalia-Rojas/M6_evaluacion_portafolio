from django.urls import path
from .views import ListaLibrosView, AutorCreateView, AutorUpdateView, AutorDeleteView, \
                   LibroCreateView, LibroUpdateView, LibroDeleteView

urlpatterns = [
    # Listado Principal
    path('', ListaLibrosView.as_view(), name='lista_libros'),

    # CRUD de Autores
    path('autores/registrar/', AutorCreateView.as_view(), name='registrar_autor'),
    path('autores/editar/<int:pk>/', AutorUpdateView.as_view(), name='editar_autor'),
    path('autores/eliminar/<int:pk>/', AutorDeleteView.as_view(), name='eliminar_autor'),

    # CRUD de Libros
    path('libros/registrar/', LibroCreateView.as_view(), name='registrar_libro'),
    path('libros/editar/<int:pk>/', LibroUpdateView.as_view(), name='editar_libro'),
    path('libros/eliminar/<int:pk>/', LibroDeleteView.as_view(), name='eliminar_libro'),
]