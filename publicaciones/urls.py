from django.urls import path
from . import views

urlpatterns = [
    # Página principal en español
    path("", views.pagina_inicio, name="inicio_defecto"),

    # Versiones disponibles: /es/ y /en/
    path("<str:idioma_cod>/", views.pagina_inicio, name="inicio_idioma"),
]
