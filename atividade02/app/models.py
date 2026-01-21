from django.db import models

class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=100)
    ano_publicacao = models.IntegerField()

    def __str__(self):
        return self.titulo

class Autor(models.Model):
    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    nacionalidade = models.CharField(max_length=100)
    resumo_biografico = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return self.nome

class Editora(models.Model):
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=200)
    cnpj = models.CharField(max_length=20)
    contato = models.CharField(max_length=100)

    def __str__(self):
        return self.nome
