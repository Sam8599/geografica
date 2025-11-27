from django.db import models
from django.conf import settings
from lines.models import Line


class RouteHistory(models.Model):
    """
    Historial de búsquedas de rutas de usuarios registrados
    Solo usuarios autenticados pueden guardar historial
    """
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, 
                           related_name='route_searches',
                           verbose_name='Usuario')
    
    # Coordenadas de origen
    origin_lat = models.FloatField(verbose_name='Latitud Origen')
    origin_lng = models.FloatField(verbose_name='Longitud Origen')
    origin_name = models.CharField(max_length=200, blank=True, null=True,
                                  verbose_name='Nombre Lugar Origen')
    
    # Coordenadas de destino
    destination_lat = models.FloatField(verbose_name='Latitud Destino')
    destination_lng = models.FloatField(verbose_name='Longitud Destino')
    destination_name = models.CharField(max_length=200, blank=True, null=True,
                                       verbose_name='Nombre Lugar Destino')
    
    # Líneas utilizadas en la ruta
    lines_used = models.ManyToManyField(Line, blank=True, 
                                       related_name='used_in_routes',
                                       verbose_name='Líneas Utilizadas')
    
    # Detalles de la ruta encontrada
    route_details = models.JSONField(blank=True, null=True,
                                    verbose_name='Detalles de la Ruta',
                                    help_text='Información completa de la ruta sugerida')
    
    # Métricas
    estimated_time_minutes = models.IntegerField(blank=True, null=True,
                                                verbose_name='Tiempo Estimado (min)')
    estimated_distance_km = models.FloatField(blank=True, null=True,
                                            verbose_name='Distancia Estimada (km)')
    
    # Favorito
    is_favorite = models.BooleanField(default=False, verbose_name='Ruta Favorita')
    
    # Timestamps
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Búsqueda')
    
    class Meta:
        db_table = 'route_history'
        verbose_name = 'Historial de Ruta'
        verbose_name_plural = 'Historial de Rutas'
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['user', '-timestamp']),
            models.Index(fields=['is_favorite']),
        ]
    
    def __str__(self):
        origin = self.origin_name or f"({self.origin_lat}, {self.origin_lng})"
        destination = self.destination_name or f"({self.destination_lat}, {self.destination_lng})"
        return f"{self.user.email} - {origin} → {destination}"


class SavedRoute(models.Model):
    """
    Rutas guardadas por el usuario (diferentes del historial)
    Permite al usuario guardar rutas frecuentes con nombre personalizado
    """
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                           related_name='saved_routes',
                           verbose_name='Usuario')
    
    name = models.CharField(max_length=100, verbose_name='Nombre de la Ruta',
                           help_text='Ej: Casa → Trabajo')
    
    # Coordenadas de origen
    origin_lat = models.FloatField(verbose_name='Latitud Origen')
    origin_lng = models.FloatField(verbose_name='Longitud Origen')
    origin_name = models.CharField(max_length=200, blank=True, null=True,
                                  verbose_name='Nombre Lugar Origen')
    
    # Coordenadas de destino
    destination_lat = models.FloatField(verbose_name='Latitud Destino')
    destination_lng = models.FloatField(verbose_name='Longitud Destino')
    destination_name = models.CharField(max_length=200, blank=True, null=True,
                                       verbose_name='Nombre Lugar Destino')
    
    # Ruta preferida del usuario
    preferred_route = models.JSONField(blank=True, null=True,
                                      verbose_name='Ruta Preferida',
                                      help_text='Detalles de la ruta que el usuario prefiere')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Última Actualización')
    
    class Meta:
        db_table = 'saved_routes'
        verbose_name = 'Ruta Guardada'
        verbose_name_plural = 'Rutas Guardadas'
        ordering = ['user', 'name']
        unique_together = ['user', 'name']
    
    def __str__(self):
        return f"{self.user.email} - {self.name}"

