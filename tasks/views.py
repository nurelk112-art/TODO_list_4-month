from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Task
from .forms import TaskForm


def get_progress():
    total = Task.objects.count()
    if total > 0:
        completed = Task.objects.filter(is_completed=True).count()
        return int((completed / total) * 100)
    return 0


def task_list(request):
    tasks = Task.objects.all()
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'form': form,
        'progress': get_progress()
    })


def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    task.is_completed = True

    # ✅ фикс: записываем время завершения
    task.completed_at = timezone.now()

    task.save()
    return redirect('task_list')


def uncomplete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    task.is_completed = False

    # ❗ очищаем время завершения
    task.completed_at = None

    task.save()
    return redirect('task_list')


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task_list')


def update_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    form = TaskForm(instance=task)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')

    return render(request, 'tasks/update_task.html', {
        'form': form
    })


def completed_tasks(request):
    return render(request, 'tasks/task_list.html', {
        'tasks': Task.objects.filter(is_completed=True),
        'form': TaskForm(),
        'progress': get_progress()
    })


def uncompleted_tasks(request):
    return render(request, 'tasks/task_list.html', {
        'tasks': Task.objects.filter(is_completed=False),
        'form': TaskForm(),
        'progress': get_progress()
    })