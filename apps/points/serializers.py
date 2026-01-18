from rest_framework import serializers
from django.contrib.gis.geos import Point as GeoPoint

from .models import Point, Message


class PointCreateSerializer(serializers.ModelSerializer):
    latitude = serializers.FloatField(write_only=True, min_value=-90, max_value=90)
    longitude = serializers.FloatField(write_only=True, min_value=-180, max_value=180)

    class Meta:
        model = Point
        fields = ("name", "description", "latitude", "longitude")

    def create(self, validated_data):
        lat = validated_data.pop("latitude")
        lon = validated_data.pop("longitude")

        validated_data["location"] = GeoPoint(lon, lat)
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class PointSearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Point
        fields = ("name", "description", "location")


class MessageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ("description", "point")

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)


class MessageSearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ("description", "point")


class GeoSearchQuerySerializer(serializers.Serializer):
    latitude = serializers.FloatField(min_value=-90, max_value=90)
    longitude = serializers.FloatField(min_value=-180, max_value=180)
    radius = serializers.FloatField(min_value=0.001, max_value=1500)