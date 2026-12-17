from django.shortcuts import render, redirect
from .forms import MatriculaForm

def view_mensagem(request):
    form = MatriculaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/edu/')
    return render(request, 'edu/index.html', {'form': form})
