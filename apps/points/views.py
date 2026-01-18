from drf_spectacular.utils import extend_schema
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.gis.geos import Point as GeoPoint
from django.contrib.gis.measure import Distance

from .serializers import PointCreateSerializer, MessageCreateSerializer, PointSearchSerializer, MessageSearchSerializer, \
    GeoSearchQuerySerializer
from .models import Point, Message


class PointCreateView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PointCreateSerializer

    @extend_schema(
        summary="Create a point",
        description="""
            This endpoint allows a user to create a point
        """,
        tags=["Points"]
    )
    def post(self, request):
        serializer = self.serializer_class(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        point = serializer.save()
        return Response(data=serializer.data, status=201)


class PointSearchView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PointSearchSerializer

    @extend_schema(
        summary="Search for points",
        description="""
            This endpoint returns all points based on geographic parameters (latitude, longitude, radius).
        """,
        tags=["Points"],
        parameters=[GeoSearchQuerySerializer]
    )
    def get(self, request, *args, **kwargs):
        query_serializer = GeoSearchQuerySerializer(data=request.query_params)
        query_serializer.is_valid(raise_exception=True)

        lat = query_serializer.validated_data["latitude"]
        lon = query_serializer.validated_data["longitude"]
        radius = query_serializer.validated_data["radius"]

        center_point = GeoPoint(lon, lat, srid=4326)

        points = Point.objects.filter(location__distance_lte=(center_point, Distance(km=radius)))

        serializer = self.serializer_class(points, many=True)
        return Response(data=serializer.data, status=200)


class MessageCreateView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = MessageCreateSerializer

    @extend_schema(
        summary="Create a message for a specified point",
        description="""
            This endpoint allows a user to create a message for point
        """,
        tags=["Messages"]
    )
    def post(self, request):
        serializer = self.serializer_class(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        message = serializer.save()
        return Response(data=serializer.data, status=201)


class MessageSearchView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = MessageSearchSerializer

    @extend_schema(
        summary="Search for points messages",
        description="""
            This endpoint returns all points messages based on geographic parameters (latitude, longitude, radius).
        """,
        tags=["Messages"],
        parameters=[GeoSearchQuerySerializer]
    )
    def get(self, request, *args, **kwargs):
        query_serializer = GeoSearchQuerySerializer(data=request.query_params)
        query_serializer.is_valid(raise_exception=True)

        lat = query_serializer.validated_data["latitude"]
        lon = query_serializer.validated_data["longitude"]
        radius = query_serializer.validated_data["radius"]

        center_point = GeoPoint(lon, lat, srid=4326)

        messages = Message.objects.filter(
            point__location__distance_lte=(center_point, Distance(km=radius))
        ).select_related("point")

        serializer = self.serializer_class(messages, many=True)
        return Response(data=serializer.data, status=200)