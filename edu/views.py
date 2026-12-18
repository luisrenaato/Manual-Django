from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import MatriculaForm


def view_mensagem(request):
    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matrícula salva com sucesso!')
            return redirect('matricula')
    else:
        form = MatriculaForm()
    return render(request, 'edu/index.html', {'form': form})
