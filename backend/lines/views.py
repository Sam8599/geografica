import math
from django.db.models import Q
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Line
from .serializers import (
    LineSerializer,
    LineListSerializer,
    LineDetailSerializer,
    LineSearchSerializer
)
from authentication.permissions import IsAdminOrReadOnly


def calculate_distance(lat1, lng1, lat2, lng2):
    """
    Calcula distancia entre dos puntos usando fórmula de Haversine
    Retorna distancia en kilómetros
    """
    R = 6371  # Radio de la Tierra en km
    
    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    delta_lat = math.radians(lat2 - lat1)
    delta_lng = math.radians(lng2 - lng1)
    
    a = (math.sin(delta_lat / 2) ** 2 +
         math.cos(lat1_rad) * math.cos(lat2_rad) *
         math.sin(delta_lng / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c


class LineViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestión de líneas de micros
    GET /api/lines/ - Listar líneas (todos)
    POST /api/lines/ - Crear línea (solo admin)
    GET /api/lines/{id}/ - Ver detalle de línea
    PUT/PATCH /api/lines/{id}/ - Actualizar línea (solo admin)
    DELETE /api/lines/{id}/ - Eliminar línea (solo admin)
    """
    permission_classes = [IsAdminOrReadOnly]
    
    def get_queryset(self):
        queryset = Line.objects.all()
        
        # Filtros opcionales
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search)
            )
        
        direction = self.request.query_params.get('direction', None)
        if direction:
            queryset = queryset.filter(direction=direction.upper())
        
        color = self.request.query_params.get('color', None)
        if color:
            queryset = queryset.filter(color_code__icontains=color)
        
        is_active = self.request.query_params.get('is_active', None)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        return queryset.order_by('name')
    
    def get_serializer_class(self):
        if self.action == 'list':
            return LineListSerializer
        elif self.action == 'retrieve':
            return LineDetailSerializer
        elif self.action == 'search_nearby':
            return LineSearchSerializer
        return LineSerializer
    
    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Activar una línea"""
        line = self.get_object()
        line.is_active = True
        line.save()
        return Response({
            'message': f'Línea {line.name} activada'
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        """Desactivar una línea"""
        line = self.get_object()
        line.is_active = False
        line.save()
        return Response({
            'message': f'Línea {line.name} desactivada'
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'])
    def search_nearby(self, request):
        """
        Buscar líneas cercanas a una coordenada
        POST /api/lines/search_nearby/
        Body: {
            "lat": -17.783,
            "lng": -63.182,
            "radius_km": 1.0
        }
        """
        serializer = LineSearchSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        lat = serializer.validated_data['lat']
        lng = serializer.validated_data['lng']
        radius_km = serializer.validated_data.get('radius_km', 1.0)
        
        nearby_lines = []
        all_lines = Line.objects.filter(is_active=True)
        
        for line in all_lines:
            # Verificar si alguna parada está dentro del radio
            if line.stops:
                for stop in line.stops:
                    if 'lat' in stop and 'lng' in stop:
                        distance = calculate_distance(
                            lat, lng,
                            float(stop['lat']), float(stop['lng'])
                        )
                        if distance <= radius_km:
                            nearby_lines.append({
                                'line': LineListSerializer(line).data,
                                'distance_km': round(distance, 2),
                                'nearest_stop': stop.get('name', 'Sin nombre')
                            })
                            break
        
        # Ordenar por distancia
        nearby_lines.sort(key=lambda x: x['distance_km'])
        
        return Response({
            'count': len(nearby_lines),
            'results': nearby_lines
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['get'])
    def buses_info(self, request, pk=None):
        """Obtener información de los buses asignados a la línea"""
        line = self.get_object()
        buses = line.buses.filter(is_deleted=False, is_active=True)
        
        buses_data = [{
            'id': bus.id,
            'number': bus.number,
            'name': bus.name,
            'color': bus.color,
            'capacity': bus.capacity,
            'company': bus.company
        } for bus in buses]
        
        return Response({
            'line': line.name,
            'total_buses': buses.count(),
            'buses': buses_data
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Estadísticas de líneas"""
        total_lines = Line.objects.count()
        active_lines = Line.objects.filter(is_active=True).count()
        inactive_lines = Line.objects.filter(is_active=False).count()
        
        # Líneas por dirección
        lines_ida = Line.objects.filter(direction='IDA').count()
        lines_vuelta = Line.objects.filter(direction='VUELTA').count()
        lines_ambas = Line.objects.filter(direction='AMBAS').count()
        
        # Total de buses asignados
        total_buses_assigned = sum(
            line.buses.filter(is_deleted=False).count()
            for line in Line.objects.all()
        )
        
        return Response({
            'total_lines': total_lines,
            'active_lines': active_lines,
            'inactive_lines': inactive_lines,
            'lines_by_direction': {
                'ida': lines_ida,
                'vuelta': lines_vuelta,
                'ambas': lines_ambas
            },
            'total_buses_assigned': total_buses_assigned
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def assign_buses(self, request, pk=None):
        """
        Asignar buses a una línea
        POST /api/lines/{id}/assign_buses/
        Body: {"bus_ids": [1, 2, 3]}
        """
        line = self.get_object()
        bus_ids = request.data.get('bus_ids', [])
        
        if not isinstance(bus_ids, list):
            return Response({
                'error': 'bus_ids debe ser una lista'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        from buses.models import Bus
        buses = Bus.objects.filter(id__in=bus_ids, is_deleted=False)
        
        if buses.count() != len(bus_ids):
            return Response({
                'error': 'Algunos buses no existen o están eliminados'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        line.buses.add(*buses)
        
        return Response({
            'message': f'{buses.count()} buses asignados a {line.name}',
            'total_buses': line.buses.filter(is_deleted=False).count()
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def remove_buses(self, request, pk=None):
        """
        Remover buses de una línea
        POST /api/lines/{id}/remove_buses/
        Body: {"bus_ids": [1, 2, 3]}
        """
        line = self.get_object()
        bus_ids = request.data.get('bus_ids', [])
        
        if not isinstance(bus_ids, list):
            return Response({
                'error': 'bus_ids debe ser una lista'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        from buses.models import Bus
        buses = Bus.objects.filter(id__in=bus_ids)
        line.buses.remove(*buses)
        
        return Response({
            'message': f'{len(bus_ids)} buses removidos de {line.name}',
            'total_buses': line.buses.filter(is_deleted=False).count()
        }, status=status.HTTP_200_OK)
