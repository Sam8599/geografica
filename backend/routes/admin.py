from django.contrib import admin
from .models import RouteHistory, SavedRoute


@admin.register(RouteHistory)
class RouteHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'origin_display', 'destination_display', 'estimated_time_minutes', 
                   'is_favorite', 'timestamp')
    list_filter = ('is_favorite', 'timestamp')
    search_fields = ('user__email', 'user__first_name', 'user__last_name', 
                    'origin_name', 'destination_name')
    ordering = ('-timestamp',)
    raw_id_fields = ('user',)
    filter_horizontal = ('lines_used',)
    date_hierarchy = 'timestamp'
    
    fieldsets = (
        ('Usuario', {
            'fields': ('user',)
        }),
        ('Origen', {
            'fields': ('origin_lat', 'origin_lng', 'origin_name')
        }),
        ('Destino', {
            'fields': ('destination_lat', 'destination_lng', 'destination_name')
        }),
        ('Ruta', {
            'fields': ('lines_used', 'route_details', 'estimated_time_minutes', 'estimated_distance_km')
        }),
        ('Estado', {
            'fields': ('is_favorite',)
        }),
        ('Fecha', {
            'fields': ('timestamp',)
        }),
    )
    
    readonly_fields = ('timestamp',)
    
    def origin_display(self, obj):
        return obj.origin_name or f"({obj.origin_lat:.4f}, {obj.origin_lng:.4f})"
    origin_display.short_description = 'Origen'
    
    def destination_display(self, obj):
        return obj.destination_name or f"({obj.destination_lat:.4f}, {obj.destination_lng:.4f})"
    destination_display.short_description = 'Destino'


@admin.register(SavedRoute)
class SavedRouteAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'origin_display', 'destination_display', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__email', 'name', 'origin_name', 'destination_name')
    ordering = ('user', 'name')
    raw_id_fields = ('user',)
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Usuario', {
            'fields': ('user', 'name')
        }),
        ('Origen', {
            'fields': ('origin_lat', 'origin_lng', 'origin_name')
        }),
        ('Destino', {
            'fields': ('destination_lat', 'destination_lng', 'destination_name')
        }),
        ('Ruta Preferida', {
            'fields': ('preferred_route',)
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')
    
    def origin_display(self, obj):
        return obj.origin_name or f"({obj.origin_lat:.4f}, {obj.origin_lng:.4f})"
    origin_display.short_description = 'Origen'
    
    def destination_display(self, obj):
        return obj.destination_name or f"({obj.destination_lat:.4f}, {obj.destination_lng:.4f})"
    destination_display.short_description = 'Destino'

