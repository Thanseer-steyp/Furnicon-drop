from django.urls import path
from .views import (
    ProductListAPIView,
    ProductRetrieveUpdateAPIView,
)


urlpatterns = [
    path("products/", ProductListAPIView.as_view()),
    path("products/<slug:slug>/", ProductRetrieveUpdateAPIView.as_view()),
]
