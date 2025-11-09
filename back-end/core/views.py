from rest_framework import viewsets, permissions
from rest_framework.response import Response
from .models import (
    Usuario, Modulo, Habitacion, Cama,
    Reporte, Notificacion, Archivo, GrupoWhatsApp
)
from .seralizers import *
# -----------------------------------------------------------
# VIEWS GENERALES
# -----------------------------------------------------------

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all().order_by('username')
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]


class ModuloViewSet(viewsets.ModelViewSet):
    queryset = Modulo.objects.all()
    serializer_class = ModuloSerializer
    permission_classes = [permissions.IsAuthenticated]


class HabitacionViewSet(viewsets.ModelViewSet):
    queryset = Habitacion.objects.all()
    serializer_class = HabitacionSerializer
    permission_classes = [permissions.IsAuthenticated]


class CamaViewSet(viewsets.ModelViewSet):
    queryset = Cama.objects.all()
    serializer_class = CamaSerializer
    permission_classes = [permissions.IsAuthenticated]


class ReporteViewSet(viewsets.ModelViewSet):
    queryset = Reporte.objects.all().order_by('-fecha')
    serializer_class = ReporteSerializer
    permission_classes = [permissions.IsAuthenticated]


class NotificacionViewSet(viewsets.ModelViewSet):
    queryset = Notificacion.objects.all().order_by('-fecha_envio')
    serializer_class = NotificacionSerializer
    permission_classes = [permissions.IsAuthenticated]


class ArchivoViewSet(viewsets.ModelViewSet):
    queryset = Archivo.objects.all().order_by('-fecha_subida')
    serializer_class = ArchivoSerializer
    permission_classes = [permissions.IsAuthenticated]


class GrupoWhatsAppViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = GrupoWhatsApp.objects.all()
    serializer_class = GrupoWhatsAppSerializer
    permission_classes = [permissions.IsAuthenticated]
