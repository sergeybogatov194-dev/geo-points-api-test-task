from django.contrib.gis.db import models

from apps.common.models import IsDeletedModel
from apps.accounts.models import User


class Point(IsDeletedModel):
    """
    Represent a geographic point on the map created by a user.

    Attributes:
        name (str): The name of the point
        description (str): The description of the point
        location (Point): Geographic location of the point (longitude, latitude)
        user (ForeignKey): Owner of the point (can be null if user was deleted)

    Methods:
        __str()__:
            Returns a string representation of the point name
    """

    name = models.CharField(max_length=255)
    description = models.TextField()
    location = models.PointField(geography=True)
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="points"
    )

    def __str__(self):
        return f"Point - {self.name}"


class Message(IsDeletedModel):
    """
    Represent a message related to a specific point.

    Attributes:
        user (ForeignKey): The user who wrote the message
        description (str): The description of the message
        point (ForeignKey): The point to which the message refers

    Methods:
        __str()__:
            Returns a string representation of the message owner
    """

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="messages"
    )
    description = models.TextField()
    point = models.ForeignKey(
        Point,
        on_delete=models.CASCADE,
        related_name="messages"
    )

    def __str__(self):
        return f"Message from {self.user}"