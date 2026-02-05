from django.urls import path
from .views import (
    DropListAPIView,
    LiveDropAPIView,
    DropDetailAPIView,
    UpcomingDropAPIView
)

urlpatterns = [
    path("drops/", DropListAPIView.as_view()),
    path("drops/live/", LiveDropAPIView.as_view()),
    path("drops/upcoming/", UpcomingDropAPIView.as_view()),
    path("drops/<slug:slug>/", DropDetailAPIView.as_view()),
]
