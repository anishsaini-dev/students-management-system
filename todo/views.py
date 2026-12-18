from django.shortcuts import render, redirect,get_object_or_404
from .models import Task
from .forms import Taskform 


def task_list(request):
     tasks = Task.objects.all().order_by('-created_at') 
     form = Taskform()
     if request.method == 'POST':
        form = Taskform(request.POST)
        if form.is_valid():              # LINE ZARURI H
            form.save()                  # SAVE KARTA H
            return redirect('task_list')
        
     return render(request, 'todo/task_list.html', {    
        'tasks': tasks,
        'form': form
    })

def toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_list')