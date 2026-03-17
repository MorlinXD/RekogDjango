from rest_framework import viewsets
from .models import Imagen
from .serializers import ImagenSerializer
from django.shortcuts import render


def index(request):
    return render(request, 'index.html')

class ImagenViewSet(viewsets.ModelViewSet):
    queryset = Imagen.objects.all()
    serializer_class = ImagenSerializer