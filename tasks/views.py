from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer


# DRF ViewSet для API
class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    # Пример кастомного эндпоинта для задач по статусу
    @action(detail=False, methods=['get'], url_path='status/(?P<status>[^/.]+)')
    def tasks_by_status(self, request, status=None):
        tasks = Task.objects.filter(status=status)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)


# Главная страница с досками
def home(request):
    # Получаем задачи по статусу
    todo_tasks = Task.objects.filter(status='todo')
    go_tasks = Task.objects.filter(status='go')
    done_tasks = Task.objects.filter(status='done')

    # Рендерим шаблон
    return render(request, 'tasks/index.html', {
        'todo_tasks': todo_tasks,
        'go_tasks': go_tasks,
        'done_tasks': done_tasks
    })

