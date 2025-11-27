from django.db.models import Q
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Bus
from .serializers import BusSerializer, BusListSerializer, BusCreateUpdateSerializer
from authentication.permissions import IsAdminOrReadOnly


class BusViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestión de buses
    GET /api/buses/ - Listar buses (todos)
    POST /api/buses/ - Crear bus (solo admin)
    GET /api/buses/{id}/ - Ver detalle de bus
    PUT/PATCH /api/buses/{id}/ - Actualizar bus (solo admin)
    DELETE /api/buses/{id}/ - Soft delete de bus (solo admin)
    """
    permission_classes = [IsAdminOrReadOnly]
    
    def get_queryset(self):
        queryset = Bus.objects.filter(is_deleted=False)
        
        # Filtros opcionales
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(number__icontains=search) |
                Q(company__icontains=search)
            )
        
        color = self.request.query_params.get('color', None)
        if color:
            queryset = queryset.filter(color__icontains=color)
        
        company = self.request.query_params.get('company', None)
        if company:
            queryset = queryset.filter(company__icontains=company)
        
        is_active = self.request.query_params.get('is_active', None)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        return queryset.order_by('number')
    
    def get_serializer_class(self):
        if self.action == 'list':
            return BusListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return BusCreateUpdateSerializer
        return BusSerializer
    
    def perform_destroy(self, instance):
        """Soft delete en lugar de eliminar permanentemente"""
        instance.soft_delete()
    
    @action(detail=True, methods=['post'])
    def restore(self, request, pk=None):
        """Restaurar un bus eliminado (solo admin)"""
        try:
            bus = Bus.objects.get(pk=pk, is_deleted=True)
            bus.is_deleted = False
            bus.save()
            serializer = self.get_serializer(bus)
            return Response({
                'message': f'Bus {bus.number} restaurado exitosamente',
                'bus': serializer.data
            }, status=status.HTTP_200_OK)
        except Bus.DoesNotExist:
            return Response({
                'error': 'Bus no encontrado o no está eliminado'
            }, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Activar un bus"""
        bus = self.get_object()
        bus.is_active = True
        bus.save()
        return Response({
            'message': f'Bus {bus.number} activado'
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        """Desactivar un bus"""
        bus = self.get_object()
        bus.is_active = False
        bus.save()
        return Response({
            'message': f'Bus {bus.number} desactivado'
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def deleted(self, request):
        """Listar buses eliminados (solo admin)"""
        queryset = Bus.objects.filter(is_deleted=True)
        serializer = BusListSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def by_company(self, request):
        """Agrupar buses por compañía"""
        company = request.query_params.get('company', None)
        if not company:
            return Response({
                'error': 'Parámetro company requerido'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        buses = Bus.objects.filter(
            company__icontains=company,
            is_deleted=False,
            is_active=True
        )
        serializer = BusListSerializer(buses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Estadísticas de buses"""
        total_buses = Bus.objects.filter(is_deleted=False).count()
        active_buses = Bus.objects.filter(is_deleted=False, is_active=True).count()
        inactive_buses = Bus.objects.filter(is_deleted=False, is_active=False).count()
        deleted_buses = Bus.objects.filter(is_deleted=True).count()
        
        # Buses por compañía
        companies = Bus.objects.filter(is_deleted=False).values_list('company', flat=True).distinct()
        buses_by_company = {
            company: Bus.objects.filter(company=company, is_deleted=False).count()
            for company in companies if company
        }
        
        return Response({
            'total_buses': total_buses,
            'active_buses': active_buses,
            'inactive_buses': inactive_buses,
            'deleted_buses': deleted_buses,
            'buses_by_company': buses_by_company
        }, status=status.HTTP_200_OK)
