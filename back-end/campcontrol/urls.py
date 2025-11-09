from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import (
    UsuarioViewSet, ModuloViewSet, HabitacionViewSet, CamaViewSet,
    ReporteViewSet, NotificacionViewSet, ArchivoViewSet, GrupoWhatsAppViewSet
)

router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet)
router.register(r'modulos', ModuloViewSet)
router.register(r'habitaciones', HabitacionViewSet)
router.register(r'camas', CamaViewSet)
router.register(r'reportes', ReporteViewSet)
router.register(r'notificaciones', NotificacionViewSet)
router.register(r'archivos', ArchivoViewSet)
router.register(r'whatsapp', GrupoWhatsAppViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
