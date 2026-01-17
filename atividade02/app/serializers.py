from django.contrib.auth.models import Group, User
from rest_framework import serializers
from .models import Livro, Autor, Editora

class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = [ 'titulo', 'autor', 'genero', 'ano_publicacao']

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = ['nome', 'data_nascimento', 'nacionalidade', 'resumo_biografico', 'email']

class EditoraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Editora
        fields = ['nome', 'endereco', 'cnpj', 'contato']

class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ["url", "username", "email", "groups"]


class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ["url", "name"]