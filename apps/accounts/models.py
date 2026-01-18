from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin

from apps.common.models import IsDeletedModel
from apps.accounts.managers import CustomUserManager

class User(IsDeletedModel, AbstractBaseUser, PermissionsMixin):
    """
    Custom user model extending AbstractBaseUser.

    Attributes:
        first_name (str): The first name of the user.
        last_name (str): The last name of the user.
        email (str): The email address of the user, used as the username field.
        is_staff (bool): Designates whether the user can log into this admin site.
        is_active (bool): Designates whether this user should be treated as active.

    Methods:
        __str()__:
            Returns a string representation of the user`s full name
    """
    first_name = models.CharField(verbose_name="First name", max_length=25, null=True)
    last_name = models.CharField(verbose_name="Last name", max_length=25, null=True)
    email = models.EmailField(verbose_name="Email address", unique=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]


    def __str__(self):
        return f"{self.first_name} {self.last_name}"

