from django.urls import path

from .views import PointCreateView, MessageCreateView, PointSearchView, MessageSearchView

urlpatterns = [
    path("points/search/messages/", MessageSearchView.as_view()),
    path("points/search/", PointSearchView.as_view()),
    path("points/messages/", MessageCreateView.as_view()),
    path("points/", PointCreateView.as_view()),
]