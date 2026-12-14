from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from .models import MensajeContacto

def contacto_view(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        asunto = request.POST.get('asunto')
        mensaje = request.POST.get('mensaje')
        
        # Guardar en Base de Datos
        MensajeContacto.objects.create(
            nombre=nombre, correo=correo, asunto=asunto, mensaje=mensaje
        )
        
        # Opcional: Enviarte un correo a ti mismo avisándote
        # (Requiere configurar el SMTP en settings.py)
        # send_mail(
        #     f"Nuevo contacto: {asunto}",
        #     f"De: {nombre} ({correo})\n\nMensaje:\n{mensaje}",
        #     'info@datapocoapoco.org',
        #     ['info@datapocoapoco.org'], # Correo de la fundación
        # )
        
        messages.success(request, "¡Gracias! Tu mensaje ha sido enviado con éxito.")
        return redirect('contacto')
        
    return render(request, 'contacto.html')