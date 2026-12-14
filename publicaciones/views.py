from django.shortcuts import render
from django.http import Http404
from .models import Publicacion

IDIOMAS_DISPONIBLES = [
    {"codigo": "es", "nombre": "Español"},
    {"codigo": "en", "nombre": "English"},
]

CODIGOS_VALIDOS = {idioma["codigo"] for idioma in IDIOMAS_DISPONIBLES}


def pagina_inicio(request, idioma_cod="es"):
    # Aceptar exclusivamente español e inglés
    if idioma_cod not in CODIGOS_VALIDOS:
        raise Http404("Idioma no disponible")

    publicaciones = (
        Publicacion.objects
        .filter(idioma=idioma_cod)
        .order_by("fecha_creacion")
    )

    contexto = {
        "publicaciones": publicaciones,
        "idioma_actual": idioma_cod,
        "idiomas": IDIOMAS_DISPONIBLES,
    }

    return render(request, "publicaciones/index.html", contexto)


def pagina_lenguas(request):
    return render(
        request,
        "publicaciones/lenguas.html",
        {"idioma_actual": "es"}
    )


def pagina_cambio_climatico(request):
    return render(
        request,
        "publicaciones/cambio_climatico.html",
        {"idioma_actual": "es"}
    )
