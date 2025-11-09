from rest_framework import serializers
from .models import (
    Usuario, Modulo, Habitacion, Cama,
    Reporte, Notificacion, Archivo, GrupoWhatsApp
)

# -----------------------------------------------------------
# SERIALIZADORES BÁSICOS
# -----------------------------------------------------------
class ModuloSerializer(serializers.ModelSerializer):
    class Meta:
        model = Modulo
        fields = '__all__'


class HabitacionSerializer(serializers.ModelSerializer):
    modulo = ModuloSerializer(read_only=True)

    class Meta:
        model = Habitacion
        fields = '__all__'


class CamaSerializer(serializers.ModelSerializer):
    habitacion = HabitacionSerializer(read_only=True)

    class Meta:
        model = Cama
        fields = '__all__'


# -----------------------------------------------------------
# USUARIO / TRABAJADOR
# -----------------------------------------------------------
class UsuarioSerializer(serializers.ModelSerializer):
    modulo = ModuloSerializer(read_only=True)
    habitacion = HabitacionSerializer(read_only=True)
    cama = CamaSerializer(read_only=True)

    class Meta:
        model = Usuario
        fields = [
            'id', 'username', 'rut', 'rol', 'telefono',
            'modulo', 'habitacion', 'cama'
        ]


# -----------------------------------------------------------
# REPORTES
# -----------------------------------------------------------
class ReporteSerializer(serializers.ModelSerializer):
    usuario = UsuarioSerializer(read_only=True)

    class Meta:
        model = Reporte
        fields = '__all__'


# -----------------------------------------------------------
# NOTIFICACIONES
# -----------------------------------------------------------
class NotificacionSerializer(serializers.ModelSerializer):
    trabajador = UsuarioSerializer(read_only=True)
    enviada_por = UsuarioSerializer(read_only=True)

    class Meta:
        model = Notificacion
        fields = '__all__'


# -----------------------------------------------------------
# ARCHIVOS
# -----------------------------------------------------------
class ArchivoSerializer(serializers.ModelSerializer):
    subido_por = UsuarioSerializer(read_only=True)

    class Meta:
        model = Archivo
        fields = '__all__'


# -----------------------------------------------------------
# GRUPO WHATSAPP
# -----------------------------------------------------------
class GrupoWhatsAppSerializer(serializers.ModelSerializer):
    class Meta:
        model = GrupoWhatsApp
        fields = '__all__'
