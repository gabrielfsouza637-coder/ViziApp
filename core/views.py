from django.shortcuts import render, get_object_or_404, redirect
from .models import Prestador, Morador, Servico, Solicitacao
from .forms import PrestadorForm, MoradorForm

def inicial(request):
    contexto = {
        'titulo': 'Bem-vindo ao ViziApp'
    }
    return render(request, 'tela-inicial.html', contexto)


def listar_servicos(request):
    servicos = Servico.objects.all()
    contexto = {
        'servicos': servicos
    }
    return render(request, 'tela-de-serviços.html', contexto)


def listar_categoria(request):
    servicos = Servico.objects.all()
    contexto = {
        'servicos': servicos
    }
    return render(request, 'tela-inicial.html', contexto)


def detalhe_servico(request, servico_id):
    servico = get_object_or_404(Servico, id=servico_id)
    contexto = {
        'servico': servico
    }
    return render(request, 'detalhe-servico.html', contexto)


def cadastrar_servico(request):
    form = PrestadorForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('listar_prestadores')

    contexto = {
        'form_prestador': form
    }
    return render(request, 'cadastrar-serviços.html', contexto)


def listar_prestadores(request):
    busca = request.GET.get('q')
    if busca:
        prestadores = Prestador.objects.filter(servico__icontains=busca)
    else:
        prestadores = Prestador.objects.all()

    contexto = {
        'prestadores': prestadores
    }
    return render(request, 'prestadores.html', contexto)


def editar_prestador(request, id):
    prestador = get_object_or_404(Prestador, id=id)
    form = PrestadorForm(request.POST or None, instance=prestador)
    if form.is_valid():
        form.save()
        return redirect('listar_prestadores')
    contexto = {
        'form_prestador': form
    }
    return render(request, 'cadastrar-serviços.html', contexto)


def remover_prestador(request, id):
    prestador = get_object_or_404(Prestador, id=id)
    prestador.delete()
    return redirect('listar_prestadores')


def login(request):
    erro = None

    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        # 1. aqui há a Verificação se é um Morador
        morador = Morador.objects.filter(email=email).first()
        if morador:
            if morador.senha == senha:
                request.session['usuario_id'] = morador.id
                request.session['usuario_nome'] = morador.nome
                request.session['tipo_usuario'] = 'morador'
                return redirect('listar_servicos')
            else:
                erro = "Senha incorreta. Tente novamente."

        # 2. Aqui, Se não for Morador, verifica se é um Prestador
        else:
            prestador = Prestador.objects.filter(email=email).first()
            if prestador:
                if prestador.senha == senha:
                    request.session['prestador_id'] = prestador.id
                    request.session['usuario_id'] = prestador.id
                    request.session['usuario_nome'] = prestador.nome
                    request.session['tipo_usuario'] = 'prestador'
                    return redirect('listar_prestadores')
                else:
                    erro = "Senha incorreta. Tente novamente."
            else:
                erro = "E-mail não encontrado no sistema."

    contexto = {
        'erro': erro
    }
    return render(request, 'login.html', contexto)


def escolher_cadastro(request):
    return render(request, 'cadastro.html')

def cadastrar_morador(request):
    if request.method == 'POST':
        form = MoradorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tela-login')
    else:
        form = MoradorForm()

    return render(request, 'cadastrar-morador.html', {'form': form})