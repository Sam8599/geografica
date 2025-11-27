from django.contrib import admin
from .models import Bus


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'color', 'company', 'capacity', 'is_active', 'created_at')
    list_filter = ('is_active', 'color', 'company', 'created_at')
    search_fields = ('name', 'number', 'company', 'color')
    ordering = ('number', 'name')
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('number', 'name', 'color', 'image')
        }),
        ('Detalles', {
            'fields': ('company', 'capacity', 'description')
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
    
    actions = ['activate_buses', 'deactivate_buses']
    
    def activate_buses(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} bus(es) activado(s) correctamente.')
    activate_buses.short_description = 'Activar buses seleccionados'
    
    def deactivate_buses(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} bus(es) desactivado(s) correctamente.')
    deactivate_buses.short_description = 'Desactivar buses seleccionados'

