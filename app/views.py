from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

def index(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            Todo.objects.create(title=title)
        return redirect('index')

    todos = Todo.objects.all().order_by('-created_at')
    return render(request, 'index.html', {'todos': todos})

def toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.completed = not todo.completed
    todo.save()
    return redirect('index')

def delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.delete()
    return redirect('index')
