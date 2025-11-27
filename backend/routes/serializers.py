from rest_framework import serializers
from .models import RouteHistory, SavedRoute
from lines.serializers import LineListSerializer
from authentication.serializers import UserSerializer


class RouteHistorySerializer(serializers.ModelSerializer):
    """
    Serializer para historial de rutas
    """
    user = UserSerializer(read_only=True)
    lines_used = LineListSerializer(many=True, read_only=True)
    lines_ids = serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, required=False,
        queryset=__import__('lines.models', fromlist=['Line']).Line.objects.all(),
        source='lines_used'
    )
    
    class Meta:
        model = RouteHistory
        fields = ['id', 'user', 'origin_lat', 'origin_lng',
                 'destination_lat', 'destination_lng',
                 'lines_used', 'lines_ids',
                 'total_distance_km', 'estimated_time_minutes', 'total_transfers',
                 'is_favorite', 'searched_at']
        read_only_fields = ['id', 'user', 'searched_at']
    
    def create(self, validated_data):
        # Asignar automáticamente el usuario del request
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class RouteHistoryListSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para listar historial
    """
    lines_count = serializers.SerializerMethodField()
    
    class Meta:
        model = RouteHistory
        fields = ['id', 'origin_lat', 'origin_lng',
                 'destination_lat', 'destination_lng', 'lines_count',
                 'total_distance_km', 'estimated_time_minutes', 'total_transfers',
                 'is_favorite', 'searched_at']
    
    def get_lines_count(self, obj):
        return obj.lines_used.count()


class SavedRouteSerializer(serializers.ModelSerializer):
    """
    Serializer para rutas guardadas
    """
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = SavedRoute
        fields = ['id', 'user', 'name', 'origin_lat', 'origin_lng',
                 'destination_lat', 'destination_lng',
                 'preferred_route', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        # Asignar automáticamente el usuario del request
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
    
    def validate_name(self, value):
        # Validar que el nombre no esté duplicado para este usuario
        user = self.context['request'].user
        instance = self.instance
        
        if SavedRoute.objects.filter(
            user=user, 
            name=value
        ).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError(
                "Ya tienes una ruta guardada con este nombre."
            )
        return value


class SavedRouteListSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para listar rutas guardadas
    """
    class Meta:
        model = SavedRoute
        fields = ['id', 'name', 'origin_lat', 'origin_lng',
                 'destination_lat', 'destination_lng',
                 'created_at', 'updated_at']


class OptimalRouteRequestSerializer(serializers.Serializer):
    """
    Serializer para solicitud de ruta óptima
    """
    origin_lat = serializers.FloatField(required=True)
    origin_lng = serializers.FloatField(required=True)
    destination_lat = serializers.FloatField(required=True)
    destination_lng = serializers.FloatField(required=True)
    optimize_by = serializers.ChoiceField(
        choices=['time', 'distance'],
        default='time',
        help_text='Optimizar por tiempo o distancia'
    )
    
    def validate_origin_lat(self, value):
        if value < -90 or value > 90:
            raise serializers.ValidationError("Latitud debe estar entre -90 y 90")
        return value
    
    def validate_origin_lng(self, value):
        if value < -180 or value > 180:
            raise serializers.ValidationError("Longitud debe estar entre -180 y 180")
        return value
    
    def validate_destination_lat(self, value):
        if value < -90 or value > 90:
            raise serializers.ValidationError("Latitud debe estar entre -90 y 90")
        return value
    
    def validate_destination_lng(self, value):
        if value < -180 or value > 180:
            raise serializers.ValidationError("Longitud debe estar entre -180 y 180")
        return value


class OptimalRouteResponseSerializer(serializers.Serializer):
    """
    Serializer para respuesta de ruta óptima
    """
    found = serializers.BooleanField()
    lines_used = LineListSerializer(many=True, required=False)
    total_distance_km = serializers.FloatField()
    estimated_time_minutes = serializers.IntegerField()
    total_transfers = serializers.IntegerField()
    message = serializers.CharField(required=False)
