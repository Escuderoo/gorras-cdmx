from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import GorraForm
from .models import Categoria, Gorra


def lista_gorras(request, categoria_id=None):
    categorias = Categoria.objects.all().order_by('nombre')
    gorras = Gorra.objects.select_related('categoria').order_by('-fecha_creacion')
    categoria_actual = None

    if categoria_id is not None:
        categoria_actual = get_object_or_404(Categoria, id=categoria_id)
        gorras = gorras.filter(categoria=categoria_actual)

    contexto = {
        'categorias': categorias,
        'gorras': gorras,
        'categoria_actual': categoria_actual,
    }
    return render(request, 'catalogo/lista_gorras.html', contexto)


@login_required
def crear_gorra(request):
    if request.method == 'POST':
        form = GorraForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('catalogo:lista_gorras')
    else:
        form = GorraForm()

    return render(request, 'catalogo/form_gorra.html', {'form': form, 'titulo': 'Agregar Nueva Gorra'})


@login_required
def editar_gorra(request, pk):
    gorra = get_object_or_404(Gorra, pk=pk)
    if request.method == 'POST':
        form = GorraForm(request.POST, request.FILES, instance=gorra)
        if form.is_valid():
            form.save()
            return redirect('catalogo:lista_gorras')
    else:
        form = GorraForm(instance=gorra)

    return render(request, 'catalogo/form_gorra.html', {'form': form, 'titulo': f'Editar: {gorra.nombre}'})


@login_required
def eliminar_gorra(request, pk):
    gorra = get_object_or_404(Gorra, pk=pk)
    if request.method == 'POST':
        gorra.delete()
        return redirect('catalogo:lista_gorras')

    return render(request, 'catalogo/confirmar_eliminar.html', {'gorra': gorra})