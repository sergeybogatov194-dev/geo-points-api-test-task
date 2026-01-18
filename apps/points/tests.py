from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.gis.geos import Point as GeoPoint

from .models import Point, Message

User = get_user_model()


class BaseAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

        self.user = User.objects.create_user(
            email="test@test.com",
            password="password123",
            first_name="test_first_name",
            last_name="test_last_name"
        )

        self.client.force_authenticate(user=self.user)


class PointCreateTest(BaseAPITestCase):
    def test_create_point(self):
        url = "/api/points/"
        data = {
            "name": "Test point",
            "description": "Test description",
            "latitude": 10.0,
            "longitude": 20.0,
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Point.objects.count(), 1)


class PointSearchTest(BaseAPITestCase):
    def test_search_points_in_radius(self):
        Point.objects.create(
            name="Point A",
            description="Test",
            location=GeoPoint(20.0, 10.0),
            user=self.user
        )

        url = "/api/points/search/?latitude=10&longitude=20&radius=50"
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)


class MessageCreateTest(BaseAPITestCase):
    def test_create_message(self):
        point = Point.objects.create(
            name="Point",
            description="Desc",
            location=GeoPoint(20.0, 10.0),
            user=self.user
        )

        url = "/api/points/messages/"
        data = {
            "description": "Test message",
            "point": str(point.id),
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Message.objects.count(), 1)


class MessageSearchTest(BaseAPITestCase):
    def test_search_messages_in_radius(self):
        point = Point.objects.create(
            name="Point",
            description="Desc",
            location=GeoPoint(20.0, 10.0),
            user=self.user
        )

        Message.objects.create(
            description="Message",
            point=point,
            user=self.user
        )

        url = "/api/points/search/messages/?latitude=10&longitude=20&radius=50"
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)


class AuthRequiredTest(TestCase):
    def test_auth_required(self):
        client = APIClient()
        response = client.get("/api/points/search/")
        self.assertEqual(response.status_code, 401)
