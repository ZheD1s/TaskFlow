from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks') 
    title = models.CharField(max_length=200) # Название задачи
    completed = models.BooleanField(default=False) # Статус задачи
    created_at = models.DateTimeField(auto_now_add=True) # Дата и время создания задачи

    def __str__(self):
        return self.title
