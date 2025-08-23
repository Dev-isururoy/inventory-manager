from rest_framework import serializers
from .models import Department, Location, Asset

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = '__all__'

class AssetSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer()
    location = LocationSerializer()

    class Meta:
        model = Asset
        fields = '__all__'
