from django.db import models

class Matricula(models.Model):
    nome = models.CharField(max_length=100)
    curso = models.CharField(max_length=100)
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} — {self.curso}"
