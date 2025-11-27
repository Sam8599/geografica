import math
from django.db.models import Q, Count
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import RouteHistory, SavedRoute
from .serializers import (
    RouteHistorySerializer,
    RouteHistoryListSerializer,
    SavedRouteSerializer,
    SavedRouteListSerializer,
    OptimalRouteRequestSerializer,
    OptimalRouteResponseSerializer
)
from authentication.permissions import IsOwnerOrAdmin
from lines.models import Line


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


def find_optimal_route(origin_lat, origin_lng, dest_lat, dest_lng, optimize_by='time'):
    """
    Encuentra la ruta óptima entre dos puntos
    Esta es una implementación básica - se puede mejorar con algoritmo Dijkstra
    """
    # Buscar líneas cercanas al origen y destino
    origin_nearby = []
    dest_nearby = []
    all_lines = Line.objects.filter(is_active=True)
    
    search_radius = 0.5  # 500 metros
    
    for line in all_lines:
        if not line.stops:
            continue
        
        # Buscar paradas cercanas al origen
        for i, stop in enumerate(line.stops):
            if 'lat' in stop and 'lng' in stop:
                dist_origin = calculate_distance(
                    origin_lat, origin_lng,
                    float(stop['lat']), float(stop['lng'])
                )
                if dist_origin <= search_radius:
                    origin_nearby.append({
                        'line': line,
                        'stop_index': i,
                        'stop': stop,
                        'distance': dist_origin
                    })
                
                # Buscar paradas cercanas al destino
                dist_dest = calculate_distance(
                    dest_lat, dest_lng,
                    float(stop['lat']), float(stop['lng'])
                )
                if dist_dest <= search_radius:
                    dest_nearby.append({
                        'line': line,
                        'stop_index': i,
                        'stop': stop,
                        'distance': dist_dest
                    })
    
    # Si no hay líneas cercanas
    if not origin_nearby or not dest_nearby:
        return {
            'found': False,
            'message': 'No se encontraron líneas cercanas',
            'lines_used': [],
            'total_distance_km': calculate_distance(origin_lat, origin_lng, dest_lat, dest_lng),
            'estimated_time_minutes': 0,
            'total_transfers': 0
        }
    
    # Buscar rutas directas (misma línea)
    direct_routes = []
    for origin_point in origin_nearby:
        for dest_point in dest_nearby:
            if origin_point['line'].id == dest_point['line'].id:
                # Verificar que el destino esté después del origen en la ruta
                if dest_point['stop_index'] > origin_point['stop_index']:
                    distance = calculate_distance(
                        float(origin_point['stop']['lat']),
                        float(origin_point['stop']['lng']),
                        float(dest_point['stop']['lat']),
                        float(dest_point['stop']['lng'])
                    )
                    direct_routes.append({
                        'line': origin_point['line'],
                        'origin_stop': origin_point['stop'],
                        'dest_stop': dest_point['stop'],
                        'distance': distance,
                        'transfers': 0
                    })
    
    # Si hay ruta directa, usar la más corta
    if direct_routes:
        best_route = min(direct_routes, key=lambda x: x['distance'])
        estimated_time = best_route['distance'] * 3  # ~3 min por km (estimado)
        
        return {
            'found': True,
            'lines_used': [best_route['line']],
            'total_distance_km': round(best_route['distance'], 2),
            'estimated_time_minutes': round(estimated_time),
            'total_transfers': 0,
            'route_details': {
                'origin_stop': best_route['origin_stop'],
                'destination_stop': best_route['dest_stop'],
                'line_name': best_route['line'].name
            }
        }
    
    # Si no hay ruta directa, buscar con 1 trasbordo
    # (Implementación simplificada - se puede mejorar)
    one_transfer_routes = []
    for origin_point in origin_nearby:
        for dest_point in dest_nearby:
            if origin_point['line'].id != dest_point['line'].id:
                # Calcular distancia total aproximada
                total_dist = (
                    origin_point['distance'] +
                    dest_point['distance'] +
                    calculate_distance(
                        float(origin_point['stop']['lat']),
                        float(origin_point['stop']['lng']),
                        float(dest_point['stop']['lat']),
                        float(dest_point['stop']['lng'])
                    )
                )
                one_transfer_routes.append({
                    'lines': [origin_point['line'], dest_point['line']],
                    'distance': total_dist,
                    'transfers': 1
                })
    
    if one_transfer_routes:
        best_route = min(one_transfer_routes, key=lambda x: x['distance'])
        estimated_time = best_route['distance'] * 3 + 5  # +5 min por trasbordo
        
        return {
            'found': True,
            'lines_used': best_route['lines'],
            'total_distance_km': round(best_route['distance'], 2),
            'estimated_time_minutes': round(estimated_time),
            'total_transfers': 1
        }
    
    # No se encontró ruta
    return {
        'found': False,
        'message': 'No se encontró ruta con las líneas disponibles',
        'lines_used': [],
        'total_distance_km': calculate_distance(origin_lat, origin_lng, dest_lat, dest_lng),
        'estimated_time_minutes': 0,
        'total_transfers': 0
    }


class RouteHistoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet para historial de rutas
    """
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Solo mostrar historial del usuario actual
        if self.request.user.is_staff:
            queryset = RouteHistory.objects.all()
        else:
            queryset = RouteHistory.objects.filter(user=self.request.user)
        
        # Filtros opcionales
        is_favorite = self.request.query_params.get('is_favorite', None)
        if is_favorite is not None:
            queryset = queryset.filter(is_favorite=is_favorite.lower() == 'true')
        
        return queryset.order_by('-searched_at')
    
    def get_serializer_class(self):
        if self.action == 'list':
            return RouteHistoryListSerializer
        return RouteHistorySerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    @action(detail=True, methods=['post'])
    def toggle_favorite(self, request, pk=None):
        """Marcar/desmarcar ruta como favorita"""
        route = self.get_object()
        
        # Verificar que el usuario sea el propietario
        if route.user != request.user and not request.user.is_staff:
            return Response({
                'error': 'No tienes permiso para modificar esta ruta'
            }, status=status.HTTP_403_FORBIDDEN)
        
        route.is_favorite = not route.is_favorite
        route.save()
        
        return Response({
            'message': 'Favorito actualizado',
            'is_favorite': route.is_favorite
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def favorites(self, request):
        """Obtener solo rutas favoritas"""
        queryset = RouteHistory.objects.filter(
            user=request.user,
            is_favorite=True
        ).order_by('-searched_at')
        
        serializer = RouteHistoryListSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Estadísticas de rutas del usuario"""
        total_searches = RouteHistory.objects.filter(user=request.user).count()
        favorites = RouteHistory.objects.filter(
            user=request.user,
            is_favorite=True
        ).count()
        
        # Líneas más usadas
        most_used_lines = RouteHistory.objects.filter(
            user=request.user
        ).values(
            'lines_used__name'
        ).annotate(
            count=Count('lines_used')
        ).order_by('-count')[:5]
        
        return Response({
            'total_searches': total_searches,
            'favorites': favorites,
            'most_used_lines': list(most_used_lines)
        }, status=status.HTTP_200_OK)


class SavedRouteViewSet(viewsets.ModelViewSet):
    """
    ViewSet para rutas guardadas
    """
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Solo mostrar rutas del usuario actual
        if self.request.user.is_staff:
            return SavedRoute.objects.all()
        return SavedRoute.objects.filter(user=self.request.user)
    
    def get_serializer_class(self):
        if self.action == 'list':
            return SavedRouteListSerializer
        return SavedRouteSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['post'])
    def find_optimal(self, request):
        """
        Encontrar ruta óptima entre dos puntos
        POST /api/routes/saved/find_optimal/
        """
        serializer = OptimalRouteRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        origin_lat = serializer.validated_data['origin_lat']
        origin_lng = serializer.validated_data['origin_lng']
        dest_lat = serializer.validated_data['destination_lat']
        dest_lng = serializer.validated_data['destination_lng']
        optimize_by = serializer.validated_data.get('optimize_by', 'time')
        
        # Encontrar ruta óptima
        result = find_optimal_route(
            origin_lat, origin_lng,
            dest_lat, dest_lng,
            optimize_by
        )
        
        # Si se encontró ruta, guardar en historial
        if result['found']:
            route_history = RouteHistory.objects.create(
                user=request.user,
                origin_lat=origin_lat,
                origin_lng=origin_lng,
                destination_lat=dest_lat,
                destination_lng=dest_lng,
                total_distance_km=result['total_distance_km'],
                estimated_time_minutes=result['estimated_time_minutes'],
                total_transfers=result['total_transfers']
            )
            route_history.lines_used.set(result['lines_used'])
            
            result['history_id'] = route_history.id
        
        return Response(result, status=status.HTTP_200_OK)


class OptimalRouteView(viewsets.ViewSet):
    """
    Vista para calcular rutas óptimas sin guardar
    """
    permission_classes = [IsAuthenticated]
    
    def create(self, request):
        """
        POST /api/routes/optimal/
        Calcula ruta óptima sin guardar en historial
        """
        serializer = OptimalRouteRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        origin_lat = serializer.validated_data['origin_lat']
        origin_lng = serializer.validated_data['origin_lng']
        dest_lat = serializer.validated_data['destination_lat']
        dest_lng = serializer.validated_data['destination_lng']
        optimize_by = serializer.validated_data.get('optimize_by', 'time')
        
        result = find_optimal_route(
            origin_lat, origin_lng,
            dest_lat, dest_lng,
            optimize_by
        )
        
        return Response(result, status=status.HTTP_200_OK)
