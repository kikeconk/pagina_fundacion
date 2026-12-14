from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina_inicio, name="inicio_defecto"),

    # Páginas específicas
    path("lenguas/", views.pagina_lenguas, name="lenguas"),
    path("cambio_climatico/", views.pagina_cambio_climatico, name="cambio_climatico"),

    # Ruta dinámica de idiomas, siempre al final
    path("<str:idioma_cod>/", views.pagina_inicio, name="inicio_idioma"),
]