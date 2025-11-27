from rest_framework import serializers
from .models import Line
from buses.serializers import BusListSerializer


class LineSerializer(serializers.ModelSerializer):
    """
    Serializer completo para líneas
    """
    buses = BusListSerializer(many=True, read_only=True)
    buses_ids = serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, required=False,
        queryset=__import__('buses.models', fromlist=['Bus']).Bus.objects.all(),
        source='buses'
    )
    
    class Meta:
        model = Line
        fields = ['id', 'name', 'number', 'description', 'origin', 'destination',
                 'route_geometry_ida', 'route_geometry_vuelta', 'direction', 
                 'color_code', 'buses', 'buses_ids', 'stops_ida', 'stops_vuelta',
                 'frequency_minutes', 'operating_hours_start', 'operating_hours_end',
                 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_color_code(self, value):
        """Validar que el color sea un código hexadecimal válido"""
        if not value.startswith('#') or len(value) != 7:
            raise serializers.ValidationError(
                "El color debe ser un código hexadecimal válido (ej: #FF0000)"
            )
        return value


class LineListSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para listar líneas
    """
    buses_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Line
        fields = ['id', 'name', 'number', 'origin', 'destination', 
                 'direction', 'color_code', 'buses_count', 'is_active']
    
    def get_buses_count(self, obj):
        return obj.buses.count()


class LineDetailSerializer(serializers.ModelSerializer):
    """
    Serializer detallado para una línea específica
    """
    buses = BusListSerializer(many=True, read_only=True)
    
    class Meta:
        model = Line
        fields = ['id', 'name', 'number', 'description', 'origin', 'destination',
                 'route_geometry_ida', 'route_geometry_vuelta', 'direction',
                 'color_code', 'buses', 'stops_ida', 'stops_vuelta',
                 'frequency_minutes', 'operating_hours_start', 'operating_hours_end',
                 'is_active', 'created_at', 'updated_at']


class LineSearchSerializer(serializers.Serializer):
    """
    Serializer para búsqueda de líneas por ubicación
    """
    latitude = serializers.FloatField(required=True)
    longitude = serializers.FloatField(required=True)
    radius_km = serializers.FloatField(required=False, default=1.0)
    
    def validate_latitude(self, value):
        if value < -90 or value > 90:
            raise serializers.ValidationError("Latitud debe estar entre -90 y 90")
        return value
    
    def validate_longitude(self, value):
        if value < -180 or value > 180:
            raise serializers.ValidationError("Longitud debe estar entre -180 y 180")
        return value
    
    def validate_radius_km(self, value):
        if value <= 0 or value > 50:
            raise serializers.ValidationError("Radio debe estar entre 0 y 50 km")
        return value
