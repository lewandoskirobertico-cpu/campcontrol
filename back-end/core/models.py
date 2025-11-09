from django.db import models
from django.contrib.auth.models import AbstractUser
# -----------------------------------------------------------
# USUARIO / TRABAJADOR
# -----------------------------------------------------------
class Usuario(AbstractUser):
    ROL_CHOICES = [
        ('admin', 'Administrador'),
        ('trabajador', 'Trabajador'),
    ]
    rut = models.CharField(max_length=12, unique=True)
    rol = models.CharField(max_length=20, choices=ROL_CHOICES, default='trabajador')
    telefono = models.CharField(max_length=20, blank=True, null=True)
    modulo = models.ForeignKey('Modulo', on_delete=models.SET_NULL, blank=True, null=True)
    habitacion = models.ForeignKey('Habitacion', on_delete=models.SET_NULL, blank=True, null=True)
    cama = models.ForeignKey('Cama', on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.rol})"


# -----------------------------------------------------------
# MODULO / HABITACION / CAMA
# -----------------------------------------------------------
class Modulo(models.Model):
    nombre_modulo = models.CharField(max_length=50)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre_modulo


class Habitacion(models.Model):
    numero = models.CharField(max_length=10)
    modulo = models.ForeignKey(Modulo, on_delete=models.CASCADE, related_name='habitaciones')
    capacidad = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.modulo.nombre_modulo} - Habitación {self.numero}"


class Cama(models.Model):
    numero_cama = models.CharField(max_length=10)
    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE, related_name='camas')
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.habitacion.numero} - Cama {self.numero_cama}"


# -----------------------------------------------------------
# REPORTES / FALLAS
# -----------------------------------------------------------
class Reporte(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En proceso'),
        ('resuelto', 'Resuelto'),
    ]

    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='reportes')
    descripcion = models.TextField()
    tipo = models.CharField(max_length=50, default='Falla')
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    fecha = models.DateTimeField(auto_now_add=True)
    imagen = models.ImageField(upload_to='reportes/', blank=True, null=True)

    def __str__(self):
        return f"{self.usuario.username} - {self.tipo} ({self.estado})"


# -----------------------------------------------------------
# NOTIFICACIONES / RECORDATORIOS
# -----------------------------------------------------------
class Notificacion(models.Model):
    titulo = models.CharField(max_length=100)
    mensaje = models.TextField()
    fecha_envio = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)
    trabajador = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='notificaciones_recibidas')
    enviada_por = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='notificaciones_enviadas')

    def __str__(self):
        return f"{self.titulo} → {self.trabajador.username}"


# -----------------------------------------------------------
# ARCHIVOS DE ASIGNACIÓN / TURNOS
# -----------------------------------------------------------
class Archivo(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50, blank=True, null=True)
    archivo = models.FileField(upload_to='archivos/')
    fecha_subida = models.DateTimeField(auto_now_add=True)
    subido_por = models.ForeignKey(Usuario, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.nombre


# -----------------------------------------------------------
# GRUPO WHATSAPP
# -----------------------------------------------------------
class GrupoWhatsApp(models.Model):
    nombre = models.CharField(max_length=100)
    enlace = models.URLField()
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre
