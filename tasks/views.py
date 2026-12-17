from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm
from datetime import date
from django.contrib.auth.decorators import login_required



def task_list(request):
    if request.user.is_authenticated:
        # задачи с прошедшей датой и выполненные — уходим в архив
        Task.objects.filter(is_done=True, due_date__lt=date.today(),
                            is_archived=False).update(is_archived=True)

        tasks = Task.objects.filter(user=request.user, is_archived=False)
        archive = Task.objects.filter(user=request.user, is_archived=True)

        # фильтр по статусу из выпадающего списка
        status = request.GET.get('status')
        if status:
            tasks = tasks.filter(status=status)
    else:
        # гость не вошёл — показываем пустые списки, без ошибки
        tasks = Task.objects.none()
        archive = Task.objects.none()

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'archive': archive,
    })


@login_required
def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.instance.user = request.user
        form.save()
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {'form': form, 'task': task})
@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_delete.html', {'task': task})