from django.db import models
from buses.models import Bus


class Line(models.Model):
    """
    Modelo para representar una línea de microbús con su recorrido
    """
    DIRECTION_CHOICES = [
        ('IDA', 'Ida'),
        ('VUELTA', 'Vuelta'),
        ('AMBAS', 'Ambas'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='Nombre de la Línea',
                           help_text='Ej: Línea 104')
    number = models.CharField(max_length=10, verbose_name='Número',
                             help_text='Ej: 104')
    description = models.TextField(blank=True, null=True, verbose_name='Descripción')
    
    # Origen y Destino
    origin = models.CharField(max_length=200, verbose_name='Origen',
                             help_text='Ej: El Quior')
    destination = models.CharField(max_length=200, verbose_name='Destino',
                                  help_text='Ej: La Ramada')
    
    # Geometría de la ruta (almacenada como JSON de coordenadas)
    # En producción se puede usar PostGIS LineStringField
    route_geometry_ida = models.JSONField(blank=True, null=True, 
                                          verbose_name='Geometría Ruta Ida',
                                          help_text='Array de coordenadas [lat, lng]')
    route_geometry_vuelta = models.JSONField(blank=True, null=True, 
                                            verbose_name='Geometría Ruta Vuelta',
                                            help_text='Array de coordenadas [lat, lng]')
    
    direction = models.CharField(max_length=10, choices=DIRECTION_CHOICES, 
                                default='AMBAS', verbose_name='Dirección')
    color_code = models.CharField(max_length=7, default='#FF0000', 
                                 verbose_name='Color en Mapa',
                                 help_text='Código hexadecimal, ej: #FF0000')
    
    # Relación con buses (opcional)
    buses = models.ManyToManyField(Bus, blank=True, related_name='lines',
                                  verbose_name='Buses asignados')
    
    # Paradas aproximadas (JSON)
    stops_ida = models.JSONField(blank=True, null=True, 
                                verbose_name='Paradas Ida',
                                help_text='Lista de paradas con coordenadas')
    stops_vuelta = models.JSONField(blank=True, null=True, 
                                   verbose_name='Paradas Vuelta',
                                   help_text='Lista de paradas con coordenadas')
    
    # Información adicional
    frequency_minutes = models.IntegerField(blank=True, null=True,
                                          verbose_name='Frecuencia (minutos)',
                                          help_text='Tiempo promedio entre buses')
    operating_hours_start = models.TimeField(blank=True, null=True,
                                           verbose_name='Hora de Inicio')
    operating_hours_end = models.TimeField(blank=True, null=True,
                                         verbose_name='Hora de Fin')
    
    is_active = models.BooleanField(default=True, verbose_name='Activo')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Última Actualización')
    
    class Meta:
        db_table = 'lines'
        verbose_name = 'Línea'
        verbose_name_plural = 'Líneas'
        ordering = ['number', 'name']
        indexes = [
            models.Index(fields=['number']),
            models.Index(fields=['is_active']),
            models.Index(fields=['origin']),
            models.Index(fields=['destination']),
        ]
    
    def __str__(self):
        return f"Línea {self.number} - {self.origin} → {self.destination}"
    
    def soft_delete(self):
        """Desactiva la línea (soft delete)"""
        self.is_active = False
        self.save()

