from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from assets.views import DepartmentViewSet, LocationViewSet, AssetViewSet

router = routers.DefaultRouter()
router.register(r'departments', DepartmentViewSet)
router.register(r'locations', LocationViewSet)
router.register(r'assets', AssetViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
