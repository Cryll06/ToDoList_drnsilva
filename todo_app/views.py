from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea
from .forms import TareaForm 

def lista_tareas(request):
    tareas = Tarea.objects.all().order_by('-creada_en')
    return render(request, 'todo_app/lista_tareas.html', {'tareas': tareas})

def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'todo_app/crear_tarea.html', {'form': form})

def eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == 'POST':
        tarea.delete()
        return redirect('lista_tareas')
    return render(request, 'todo_app/confirmar_eliminar.html', {'tarea': tarea})

def completar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada 
    tarea.save()
    return redirect('lista_tareas')