from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.utils import timezone
from datetime import timedelta
import secrets


class UserManager(BaseUserManager):
    """
    Custom user manager for email-based authentication
    """
    def create_user(self, email, first_name, last_name, password=None, **extra_fields):
        """Create and return a regular user with an email and password."""
        if not email:
            raise ValueError('El campo Email es obligatorio')
        if not first_name:
            raise ValueError('El campo Nombre es obligatorio')
        if not last_name:
            raise ValueError('El campo Apellido es obligatorio')
            
        email = self.normalize_email(email)
        # Generate unique username from email if not provided
        username = extra_fields.pop('username', email)
        user = self.model(
            email=email,
            first_name=first_name,
            last_name=last_name,
            username=username,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, first_name, last_name, password=None, **extra_fields):
        """Create and return a superuser with an email and password."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser debe tener is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser debe tener is_superuser=True.')
            
        return self.create_user(email, first_name, last_name, password, **extra_fields)


class User(AbstractUser):
    """
    Custom User model para sistema de rutas de microbuses
    Dos tipos de usuario: Usuario regular y Administrador
    """
    
    # Override username to make it optional (using email as identifier)
    username = models.CharField(max_length=150, unique=True, db_index=True)
    email = models.EmailField(unique=True, verbose_name='Correo Electrónico')
    first_name = models.CharField(max_length=30, verbose_name='Nombre')
    last_name = models.CharField(max_length=30, verbose_name='Apellido')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Foto de Perfil')
    
    # Contact Information
    phone = models.CharField(max_length=15, blank=True, null=True, verbose_name='Teléfono')
    address = models.TextField(blank=True, null=True, verbose_name='Dirección')
    date_of_birth = models.DateField(blank=True, null=True, verbose_name='Fecha de Nacimiento')
    identification_number = models.CharField(max_length=20, blank=True, null=True, unique=True, verbose_name='CI')
    
    # Account Status
    is_email_verified = models.BooleanField(default=False, verbose_name='Email Verificado')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Registro')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Última Actualización')
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']
    
    objects = UserManager()
    
    class Meta:
        db_table = 'users'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        swappable = 'AUTH_USER_MODEL'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"
    
    def get_full_name(self):
        """Retorna el nombre completo del usuario"""
        return f"{self.first_name} {self.last_name}".strip()
    
    @property
    def is_admin(self):
        """Verifica si el usuario es administrador"""
        return self.is_superuser or self.is_staff
    
    def soft_delete(self):
        """Desactiva la cuenta del usuario (soft delete)"""
        self.is_active = False
        self.save()
    
    def reactivate(self):
        """Reactiva la cuenta del usuario"""
        self.is_active = True
        self.save()


class UserProfile(models.Model):
    """
    Perfil extendido para usuarios
    Almacena preferencias de rutas y configuraciones
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True, verbose_name='Biografía')
    location = models.CharField(max_length=100, blank=True, null=True, verbose_name='Ubicación')
    timezone = models.CharField(max_length=50, default='America/La_Paz', verbose_name='Zona Horaria')
    notification_preferences = models.JSONField(default=dict, verbose_name='Preferencias de Notificación')
    
    # Preferences for microbus app
    favorite_lines = models.JSONField(default=list, verbose_name='Líneas Favoritas', 
                                       help_text='Lista de IDs de líneas favoritas')
    preferred_language = models.CharField(max_length=5, default='es', 
                                           choices=[('es', 'Español'), ('en', 'English')],
                                           verbose_name='Idioma Preferido')
    
    class Meta:
        db_table = 'user_profiles'
        verbose_name = 'Perfil de Usuario'
        verbose_name_plural = 'Perfiles de Usuario'
    
    def __str__(self):
        return f"Perfil de {self.user.get_full_name()}"


class PasswordResetToken(models.Model):
    """
    Token para recuperación de contraseña
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='password_reset_tokens')
    token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)
    used_at = models.DateTimeField(null=True, blank=True)
    
    def save(self, *args, **kwargs):
        if not self.token:
            self.token = secrets.token_urlsafe(32)
        if not self.expires_at:
            # Token expira en 1 hora
            self.expires_at = timezone.now() + timedelta(hours=1)
        super().save(*args, **kwargs)
    
    def is_expired(self):
        return timezone.now() > self.expires_at
    
    def is_valid(self):
        return not self.is_used and not self.is_expired()
    
    def use_token(self):
        """Marcar token como usado"""
        self.is_used = True
        self.used_at = timezone.now()
        self.save()
    
    class Meta:
        db_table = 'password_reset_tokens'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['token']),
            models.Index(fields=['user', '-created_at']),
        ]
        verbose_name = 'Token de Recuperación'
        verbose_name_plural = 'Tokens de Recuperación'
    
    def __str__(self):
        return f"Token de recuperación para {self.user.email}"


class EmailVerificationToken(models.Model):
    """
    Token para verificación de email
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='email_verification_tokens')
    token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)
    used_at = models.DateTimeField(null=True, blank=True)
    
    def save(self, *args, **kwargs):
        if not self.token:
            self.token = secrets.token_urlsafe(32)
        if not self.expires_at:
            # Token expira en 24 horas
            self.expires_at = timezone.now() + timedelta(hours=24)
        super().save(*args, **kwargs)
    
    def is_expired(self):
        return timezone.now() > self.expires_at
    
    def is_valid(self):
        return not self.is_used and not self.is_expired()
    
    def use_token(self):
        """Marcar token como usado y verificar email del usuario"""
        self.is_used = True
        self.used_at = timezone.now()
        self.user.is_email_verified = True
        self.user.save()
        self.save()
    
    class Meta:
        db_table = 'email_verification_tokens'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['token']),
            models.Index(fields=['user', '-created_at']),
        ]
        verbose_name = 'Token de Verificación'
        verbose_name_plural = 'Tokens de Verificación'
    
    def __str__(self):
        return f"Token de verificación para {self.user.email}"

