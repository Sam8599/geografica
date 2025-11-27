from django.db import models
from django.core.validators import MinValueValidator


class Bus(models.Model):
    """
    Modelo para representar un microbus o bus
    """
    name = models.CharField(max_length=100, verbose_name='Nombre del Bus', 
                           help_text='Ej: Bus 104 Roja')
    number = models.CharField(max_length=10, verbose_name='Número de Línea', 
                             help_text='Ej: 104')
    color = models.CharField(max_length=50, blank=True, null=True, verbose_name='Color del Bus',
                            help_text='Ej: Roja, Azul, Verde')
    image = models.ImageField(upload_to='buses/', blank=True, null=True, 
                             verbose_name='Imagen del Bus')
    company = models.CharField(max_length=100, blank=True, null=True, 
                              verbose_name='Empresa de Transporte')
    capacity = models.IntegerField(validators=[MinValueValidator(1)], 
                                   blank=True, null=True,
                                   verbose_name='Capacidad de Pasajeros')
    description = models.TextField(blank=True, null=True, verbose_name='Descripción')
    
    is_active = models.BooleanField(default=True, verbose_name='Activo')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Última Actualización')
    
    class Meta:
        db_table = 'buses'
        verbose_name = 'Bus'
        verbose_name_plural = 'Buses'
        ordering = ['number', 'name']
        indexes = [
            models.Index(fields=['number']),
            models.Index(fields=['is_active']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.number})"
    
    def soft_delete(self):
        """Desactiva el bus (soft delete)"""
        self.is_active = False
        self.save()

