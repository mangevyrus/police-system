from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import CustodyLogViewSet

router = DefaultRouter()

router.register(
    'custody',
    CustodyLogViewSet,
    basename='custody'
)

urlpatterns = [
    path('', include(router.urls)),
]