from django.db import models

#Criação dos modelos que serão armazenados nos bancos de dados

class Tarefa(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    concluida = models.BooleanField(default=False)
    data_criacao = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.titulo

