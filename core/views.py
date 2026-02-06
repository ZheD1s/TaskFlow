from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.http import JsonResponse
import json

def index(request):
    tasks = Task.objects.all()
    form = TaskForm()
    return render(request, 'core/index.html', {'tasks': tasks, 'form': form})

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'success': True})
    return redirect('index')

def edit_task_ajax(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=task_id)
        data = json.loads(request.body)
        task.title = data.get('title', task.title)
        task.save()
        return JsonResponse({'title': task.title})
    return JsonResponse({'error': 'Метод не разрешён'}, status=405)

def add_task_ajax(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        title = data.get('title', '').strip()
        if title:
            task = Task.objects.create(title=title)
            return JsonResponse({'id': task.id, 'title': task.title})
    return JsonResponse({'error': 'Некорректные данные'}, status=400)
