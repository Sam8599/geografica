from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import User, UserProfile, PasswordResetToken, EmailVerificationToken


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'first_name', 'last_name', 'is_staff', 'is_active', 'is_email_verified', 'created_at')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'is_email_verified', 'created_at')
    search_fields = ('email', 'first_name', 'last_name', 'phone', 'identification_number')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Información Personal', {'fields': ('first_name', 'last_name', 'avatar', 'phone', 'address', 
                                              'date_of_birth', 'identification_number')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser', 'is_email_verified',
                                  'groups', 'user_permissions')}),
        ('Fechas Importantes', {'fields': ('last_login', 'created_at', 'updated_at')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at', 'last_login')
    
    def get_fieldsets(self, request, obj=None):
        if not obj:
            return self.add_fieldsets
        return super().get_fieldsets(request, obj)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'location', 'preferred_language', 'timezone')
    search_fields = ('user__email', 'user__first_name', 'user__last_name', 'location')
    list_filter = ('preferred_language', 'timezone')
    raw_id_fields = ('user',)
    
    fieldsets = (
        ('Usuario', {'fields': ('user',)}),
        ('Información de Perfil', {'fields': ('bio', 'location', 'timezone')}),
        ('Preferencias de la App', {'fields': ('preferred_language', 'favorite_lines', 'notification_preferences')}),
    )


@admin.register(PasswordResetToken)
class PasswordResetTokenAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'expires_at', 'is_used', 'is_valid_status')
    list_filter = ('is_used', 'created_at')
    search_fields = ('user__email', 'token')
    readonly_fields = ('token', 'created_at', 'expires_at', 'used_at')
    raw_id_fields = ('user',)
    date_hierarchy = 'created_at'
    
    def is_valid_status(self, obj):
        if obj.is_valid():
            return format_html('<span style="color: green;">✓ Válido</span>')
        elif obj.is_expired():
            return format_html('<span style="color: red;">✗ Expirado</span>')
        else:
            return format_html('<span style="color: orange;">✗ Usado</span>')
    is_valid_status.short_description = 'Estado'


@admin.register(EmailVerificationToken)
class EmailVerificationTokenAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'expires_at', 'is_used', 'is_valid_status')
    list_filter = ('is_used', 'created_at')
    search_fields = ('user__email', 'token')
    readonly_fields = ('token', 'created_at', 'expires_at', 'used_at')
    raw_id_fields = ('user',)
    date_hierarchy = 'created_at'
    
    def is_valid_status(self, obj):
        if obj.is_valid():
            return format_html('<span style="color: green;">✓ Válido</span>')
        elif obj.is_expired():
            return format_html('<span style="color: red;">✗ Expirado</span>')
        else:
            return format_html('<span style="color: orange;">✗ Usado</span>')
    is_valid_status.short_description = 'Estado'

