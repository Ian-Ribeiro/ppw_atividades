from django.contrib.auth.models import Group, User
from rest_framework import permissions, viewsets

from app.serializers import GroupSerializer, UserSerializer
from rest_framework.viewsets import ModelViewSet
from .models import Livro, Autor, Editora
from .serializers import LivroSerializer, AutorSerializer, EditoraSerializer

from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def livros_view(request):
    return render(request, 'livros.html')

def autores_view(request):
    return render(request, 'autores.html')

def editoras_view(request):
    return render(request, 'editoras.html')


class LivroViewSet(ModelViewSet):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer

class AutorViewSet(ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer

class EditoraViewSet(ModelViewSet):
    queryset = Editora.objects.all()
    serializer_class = EditoraSerializer

class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited.
    """

    queryset = User.objects.all().order_by("-date_joined")
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class GroupViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows groups to be viewed or edited.
    """

    queryset = Group.objects.all().order_by("name")
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]
