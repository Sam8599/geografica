from django.contrib import admin
from .models import Line


@admin.register(Line)
class LineAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'origin', 'destination', 'direction', 'is_active', 'created_at')
    list_filter = ('is_active', 'direction', 'created_at')
    search_fields = ('name', 'number', 'origin', 'destination')
    ordering = ('number', 'name')
    filter_horizontal = ('buses',)
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('number', 'name', 'description')
        }),
        ('Recorrido', {
            'fields': ('origin', 'destination', 'direction', 'color_code')
        }),
        ('Geometría de Rutas', {
            'fields': ('route_geometry_ida', 'route_geometry_vuelta'),
            'classes': ('collapse',)
        }),
        ('Paradas', {
            'fields': ('stops_ida', 'stops_vuelta'),
            'classes': ('collapse',)
        }),
        ('Información Operativa', {
            'fields': ('buses', 'frequency_minutes', 'operating_hours_start', 'operating_hours_end')
        }),
        ('Estado', {
            'fields': ('is_active',)
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')
    
    actions = ['activate_lines', 'deactivate_lines']
    
    def activate_lines(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} línea(s) activada(s) correctamente.')
    activate_lines.short_description = 'Activar líneas seleccionadas'
    
    def deactivate_lines(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} línea(s) desactivada(s) correctamente.')
    deactivate_lines.short_description = 'Desactivar líneas seleccionadas'

