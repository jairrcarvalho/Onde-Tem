from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ComercioForm
from .models import Categoria, Comercio


def inicio(request):
    termo = request.GET.get("q", "").strip()
    categorias = Categoria.objects.filter(ativa=True)
    comercios = Comercio.objects.filter(aprovado=True).select_related("categoria")
    if termo:
        comercios = comercios.filter(
            Q(nome__icontains=termo) |
            Q(categoria__nome__icontains=termo) |
            Q(bairro__icontains=termo) |
            Q(endereco__icontains=termo)
        )
    return render(request, "comercios/inicio.html", {
        "categorias": categorias,
        "comercios": comercios[:12],
        "termo": termo,
    })


def categoria(request, slug):
    categoria_obj = get_object_or_404(Categoria, slug=slug, ativa=True)
    comercios = Comercio.objects.filter(aprovado=True, categoria=categoria_obj)
    return render(request, "comercios/categoria.html", {
        "categoria": categoria_obj,
        "comercios": comercios,
    })


def detalhes(request, pk):
    comercio = get_object_or_404(Comercio, pk=pk, aprovado=True)
    return render(request, "comercios/detalhes.html", {"comercio": comercio})


def solicitar_cadastro(request):
    if request.method == "POST":
        form = ComercioForm(request.POST, request.FILES)
        if form.is_valid():
            comercio = form.save(commit=False)
            comercio.aprovado = False
            comercio.save()
            messages.success(request, "Solicitação enviada. O estabelecimento aparecerá após a aprovação.")
            return redirect("solicitar_cadastro")
    else:
        form = ComercioForm()
    return render(request, "comercios/cadastro.html", {"form": form})
