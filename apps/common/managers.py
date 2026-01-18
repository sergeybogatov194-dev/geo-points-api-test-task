from django.db import models
from django.utils import timezone


class GetOrNoneQuerySet(models.QuerySet):
    """
    Custom QuerySet that adds get_or_none() helper.

    Allows safe retrieval of a single object without raising DoesNotExist exception.
    """

    def get_or_none(self, **kwargs):
        try:
            return self.get(**kwargs)
        except self.model.DoesNotExist:
            return None


class GetOrNoneManager(models.Manager):
    """Adds get_or_none method to objects"""

    def get_queryset(self):
        return GetOrNoneQuerySet(self.model)

    def get_or_none(self, **kwargs):
        return self.get_queryset().get_or_none(**kwargs)


class IsDeletedQuerySet(GetOrNoneQuerySet):
    """
    QuerySet with soft-delete support.

    By default delete() performs soft delete.
    User delete(hard_delete=True) for permanent removal.
    """

    def delete(self, hard_delete=False):
        if hard_delete:
            return super().delete()
        else:
            return self.update(is_deleted=True, deleted_at=timezone.now())


class IsDeletedManager(GetOrNoneManager):
    """
    Manager that hides soft-deleted records by default.
    """
    def get_queryset(self):
        return IsDeletedQuerySet(self.model).filter(is_deleted=False)

    def unfiltered(self):
        return IsDeletedQuerySet(self.model)

    def hard_delete(self):
        return self.unfiltered().delete(hard_delete=True)