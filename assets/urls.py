from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AssetViewSet, DepartmentViewSet, LocationViewSet

router = DefaultRouter()
router.register(r'assets', AssetViewSet)
router.register(r'departments', DepartmentViewSet)
router.register(r'locations', LocationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
