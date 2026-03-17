from rest_framework.routers import DefaultRouter
from django.urls import include, path
from .views import ImagenViewSet, index

router = DefaultRouter()
router.register(r'imagenes', ImagenViewSet)

urlpatterns = [
    path('', index, name='index'),
    path('api/', include(router.urls)),
]