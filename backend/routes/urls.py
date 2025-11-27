from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import RouteHistoryViewSet, SavedRouteViewSet, OptimalRouteView

router = DefaultRouter()
router.register(r'history', RouteHistoryViewSet, basename='route-history')
router.register(r'saved', SavedRouteViewSet, basename='saved-route')
router.register(r'optimal', OptimalRouteView, basename='optimal-route')

urlpatterns = [
    path('', include(router.urls)),
]
