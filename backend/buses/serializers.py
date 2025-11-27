from rest_framework import serializers
from .models import Bus


class BusSerializer(serializers.ModelSerializer):
    """
    Serializer para el modelo Bus
    """
    class Meta:
        model = Bus
        fields = ['id', 'name', 'number', 'color', 'image', 'company', 
                 'capacity', 'description', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_capacity(self, value):
        if value is not None and value <= 0:
            raise serializers.ValidationError("La capacidad debe ser mayor a 0.")
        return value


class BusListSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para listar buses
    """
    class Meta:
        model = Bus
        fields = ['id', 'name', 'number', 'color', 'image', 'company', 'is_active']


class BusCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer para crear/actualizar buses (solo admin)
    """
    class Meta:
        model = Bus
        fields = ['name', 'number', 'color', 'image', 'company', 
                 'capacity', 'description', 'is_active']
    
    def validate_number(self, value):
        # Validar que el número no esté duplicado (excepto en update)
        instance = self.instance
        if Bus.objects.filter(number=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("Ya existe un bus con este número.")
        return value
