from .forms import TarefaForm, ProjetoForm, EtiquetaForm
from django.contrib import messages
from django.contrib.auth import login, authenticate, get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q, Count
from django.utils import timezone
from datetime import timedelta
import json
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView, TemplateView
from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarefa, Projeto, Etiqueta, ChecklistItem, Notificacao, ConfiguracaoUsuario
import logging
logger = logging.getLogger('tarefas')

# NOVO PROCESSO DE LOGIN DO ZERO
from django import forms


def home(request):
    """Página inicial - redireciona para dashboard se logado"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'tarefas/home.html')


def registro(request):
    """View para registro de novos usuários"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Criar configuração padrão para o usuário
            ConfiguracaoUsuario.objects.create(usuario=user)
            username = form.cleaned_data.get('username')
            messages.success(request, f'Conta criada para {username}!')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})

class DashboardView(LoginRequiredMixin, View):
    def get(self, request):
        usuario = request.user
        total_tarefas = usuario.tarefas.count()
        tarefas_concluidas = usuario.tarefas.filter(concluida=True).count()
        tarefas_pendentes = total_tarefas - tarefas_concluidas
        total_projetos = usuario.projetos.count()
        projetos_concluidos = usuario.projetos.filter(concluido=True).count()
        taxa_conclusao = (tarefas_concluidas / total_tarefas * 100) if total_tarefas > 0 else 0
        data_limite = timezone.now().date() + timedelta(days=3)
        tarefas_prazo_proximo = usuario.tarefas.filter(
            data_entrega__lte=data_limite,
            data_entrega__gte=timezone.now().date(),
            concluida=False
        ).order_by('data_entrega')
        tarefas_vencidas = usuario.tarefas.filter(
            data_entrega__lt=timezone.now().date(),
            concluida=False
        ).order_by('data_entrega')
        etiquetas_populares = Etiqueta.objects.filter(
            tarefas__usuario=usuario
        ).annotate(
            total_tarefas=Count('tarefas')
        ).order_by('-total_tarefas')[:5]
        projetos_andamento = usuario.projetos.filter(concluido=False).order_by('-criado_em')[:5]
        notificacoes_nao_lidas = usuario.notificacoes.filter(lida=False).count()
        context = {
            'total_tarefas': total_tarefas,
            'tarefas_concluidas': tarefas_concluidas,
            'tarefas_pendentes': tarefas_pendentes,
            'total_projetos': total_projetos,
            'projetos_concluidos': projetos_concluidos,
            'taxa_conclusao': round(taxa_conclusao, 1),
            'tarefas_prazo_proximo': tarefas_prazo_proximo,
            'tarefas_vencidas': tarefas_vencidas,
            'etiquetas_populares': etiquetas_populares,
            'projetos_andamento': projetos_andamento,
            'notificacoes_nao_lidas': notificacoes_nao_lidas,
        }
        return render(request, 'tarefas/dashboard.html', context)


class ListaTarefasView(LoginRequiredMixin, View):
    def get(self, request):
        tarefas = request.user.tarefas.all()
        status = request.GET.get('status')
        etiqueta_id = request.GET.get('etiqueta')
        projeto_id = request.GET.get('projeto')
        prioridade = request.GET.get('prioridade')
        busca = request.GET.get('busca')
        if status == 'concluidas':
            tarefas = tarefas.filter(concluida=True)
        elif status == 'pendentes':
            tarefas = tarefas.filter(concluida=False)
        if etiqueta_id:
            tarefas = tarefas.filter(etiquetas__id=etiqueta_id)
        if projeto_id:
            tarefas = tarefas.filter(projeto__id=projeto_id)
        if prioridade:
            tarefas = tarefas.filter(prioridade=prioridade)
        if busca:
            tarefas = tarefas.filter(Q(titulo__icontains=busca) | Q(descricao__icontains=busca))
        etiquetas = Etiqueta.objects.filter(tarefas__usuario=request.user).distinct()
        projetos = request.user.projetos.all()
        context = {
            'tarefas': tarefas,
            'etiquetas': etiquetas,
            'projetos': projetos,
            'filtros_ativos': {
                'status': status,
                'etiqueta_id': etiqueta_id,
                'projeto_id': projeto_id,
                'prioridade': prioridade,
                'busca': busca,
            }
        }
        return render(request, 'tarefas/lista_tarefas.html', context)


class CriarTarefaView(LoginRequiredMixin, View):
    def get(self, request):
        form = TarefaForm(user=request.user)
        return render(request, 'tarefas/criar_tarefa.html', {'form': form})
    def post(self, request):
        form = TarefaForm(request.POST, user=request.user)
        if form.is_valid():
            tarefa = form.save(commit=False)
            tarefa.usuario = request.user
            tarefa.save()
            form.save_m2m()
            checklist_items = request.POST.getlist('checklist_items')
            for i, item_texto in enumerate(checklist_items):
                if item_texto.strip():
                    ChecklistItem.objects.create(
                        tarefa=tarefa,
                        texto=item_texto.strip(),
                        ordem=i
                    )
            messages.success(request, 'Tarefa criada com sucesso!')
            return redirect('lista_tarefas')
        return render(request, 'tarefas/criar_tarefa.html', {'form': form})


class EditarTarefaView(LoginRequiredMixin, View):
    def get(self, request, tarefa_id):
        tarefa = get_object_or_404(Tarefa, id=tarefa_id, usuario=request.user)
        form = TarefaForm(instance=tarefa, user=request.user)
        return render(request, 'tarefas/editar_tarefa.html', {'form': form, 'tarefa': tarefa})
    def post(self, request, tarefa_id):
        tarefa = get_object_or_404(Tarefa, id=tarefa_id, usuario=request.user)
        form = TarefaForm(request.POST, instance=tarefa, user=request.user)
        if form.is_valid():
            form.save()
            tarefa.checklist_items.all().delete()
            checklist_items = request.POST.getlist('checklist_items')
            for i, item_texto in enumerate(checklist_items):
                if item_texto.strip():
                    ChecklistItem.objects.create(
                        tarefa=tarefa,
                        texto=item_texto.strip(),
                        ordem=i
                    )
            messages.success(request, 'Tarefa atualizada com sucesso!')
            return redirect('lista_tarefas')
        return render(request, 'tarefas/editar_tarefa.html', {'form': form, 'tarefa': tarefa})


class DetalheTarefaView(LoginRequiredMixin, DetailView):
    model = Tarefa
    template_name = 'tarefas/detalhe_tarefa.html'
    context_object_name = 'tarefa'
    def get_queryset(self):
        return Tarefa.objects.filter(usuario=self.request.user)


class ExcluirTarefaView(LoginRequiredMixin, DeleteView):
    model = Tarefa
    template_name = 'tarefas/confirmar_exclusao_tarefa.html'
    success_url = '/tarefas/'  # Ajuste conforme sua URL
    def get_queryset(self):
        return Tarefa.objects.filter(usuario=self.request.user)
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Tarefa excluída com sucesso!')
        return super().delete(request, *args, **kwargs)


class ToggleTarefaView(LoginRequiredMixin, View):
    def post(self, request, tarefa_id):
        tarefa = get_object_or_404(Tarefa, id=tarefa_id, usuario=request.user)
        if tarefa.concluida:
            tarefa.desmarcar_conclusao()
        else:
            tarefa.marcar_como_concluida()
        return JsonResponse({
            'success': True,
            'concluida': tarefa.concluida,
            'data_conclusao': tarefa.data_conclusao.isoformat() if tarefa.data_conclusao else None
        })


class ListaProjetosView(LoginRequiredMixin, View):
    def get(self, request):
        projetos = request.user.projetos.all()
        status = request.GET.get('status')
        busca = request.GET.get('busca')
        if status == 'concluidos':
            projetos = projetos.filter(concluido=True)
        elif status == 'andamento':
            projetos = projetos.filter(concluido=False)
        if busca:
            projetos = projetos.filter(Q(titulo__icontains=busca) | Q(descricao__icontains=busca))
        context = {
            'projetos': projetos,
            'filtros_ativos': {
                'status': status,
                'busca': busca,
            }
        }
        return render(request, 'tarefas/lista_projetos.html', context)


class CriarProjetoView(LoginRequiredMixin, View):
    def get(self, request):
        form = ProjetoForm()
        return render(request, 'tarefas/criar_projeto.html', {'form': form})
    def post(self, request):
        form = ProjetoForm(request.POST)
        if form.is_valid():
            projeto = form.save(commit=False)
            projeto.usuario = request.user
            projeto.save()
            messages.success(request, 'Projeto criado com sucesso!')
            return redirect('lista_projetos')
        return render(request, 'tarefas/criar_projeto.html', {'form': form})


class EditarProjetoView(LoginRequiredMixin, View):
    def get(self, request, projeto_id):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuario=request.user)
        form = ProjetoForm(instance=projeto)
        return render(request, 'tarefas/editar_projeto.html', {'form': form, 'projeto': projeto})
    def post(self, request, projeto_id):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuario=request.user)
        form = ProjetoForm(request.POST, instance=projeto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Projeto atualizado com sucesso!')
            return redirect('lista_projetos')
        return render(request, 'tarefas/editar_projeto.html', {'form': form, 'projeto': projeto})


class DetalheProjetoView(LoginRequiredMixin, DetailView):
    model = Projeto
    template_name = 'tarefas/detalhe_projeto.html'
    context_object_name = 'projeto'
    def get_queryset(self):
        return Projeto.objects.filter(usuario=self.request.user)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tarefas'] = self.object.tarefas.all().order_by('-criado_em')
        return context


class ExcluirProjetoView(LoginRequiredMixin, DeleteView):
    model = Projeto
    template_name = 'tarefas/confirmar_exclusao_projeto.html'
    success_url = '/projetos/'  # Ajuste conforme sua URL
    def get_queryset(self):
        return Projeto.objects.filter(usuario=self.request.user)
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Projeto excluído com sucesso!')
        return super().delete(request, *args, **kwargs)


class CalendarioView(LoginRequiredMixin, View):
    def get(self, request):
        tarefas_com_data = request.user.tarefas.filter(
            Q(data_inicio__isnull=False) | Q(data_entrega__isnull=False)
        )
        projetos_com_data = request.user.projetos.filter(
            Q(data_inicio__isnull=False) | Q(data_fim__isnull=False)
        )
        eventos = []
        for tarefa in tarefas_com_data:
            if tarefa.data_inicio:
                eventos.append({
                    'title': f'Início: {tarefa.titulo}',
                    'start': tarefa.data_inicio.isoformat(),
                    'color': '#10B981' if tarefa.concluida else '#3B82F6',
                    'url': f'/tarefas/{tarefa.id}/',
                    'type': 'tarefa'
                })
            if tarefa.data_entrega:
                cor = '#EF4444' if getattr(tarefa, 'prazo_vencido', False) else '#F59E0B' if getattr(tarefa, 'prazo_proximo', False) else '#6B7280'
                eventos.append({
                    'title': f'Entrega: {tarefa.titulo}',
                    'start': tarefa.data_entrega.isoformat(),
                    'color': cor,
                    'url': f'/tarefas/{tarefa.id}/',
                    'type': 'tarefa'
                })
        for projeto in projetos_com_data:
            if projeto.data_inicio:
                eventos.append({
                    'title': f'Projeto: {projeto.titulo}',
                    'start': projeto.data_inicio.isoformat(),
                    'end': projeto.data_fim.isoformat() if projeto.data_fim else None,
                    'color': '#8B5CF6',
                    'url': f'/projetos/{projeto.id}/',
                    'type': 'projeto'
                })
        context = {
            'eventos': json.dumps(eventos),
        }
        return render(request, 'tarefas/calendario.html', context)


class GerenciarEtiquetasView(LoginRequiredMixin, View):
    def get(self, request):
        etiquetas = Etiqueta.objects.filter(tarefas__usuario=request.user).distinct()
        form = EtiquetaForm()
        context = {
            'etiquetas': etiquetas,
            'form': form,
        }
        return render(request, 'tarefas/gerenciar_etiquetas.html', context)
    def post(self, request):
        etiquetas = Etiqueta.objects.filter(tarefas__usuario=request.user).distinct()
        form = EtiquetaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Etiqueta criada com sucesso!')
            return redirect('gerenciar_etiquetas')
        context = {
            'etiquetas': etiquetas,
            'form': form,
        }
        return render(request, 'tarefas/gerenciar_etiquetas.html', context)


class NotificacoesView(LoginRequiredMixin, View):
    def get(self, request):
        notificacoes = request.user.notificacoes.all().order_by('-criado_em')
        notificacoes.filter(lida=False).update(lida=True)
        context = {
            'notificacoes': notificacoes,
        }
        return render(request, 'tarefas/notificacoes.html', context)


User = get_user_model()

class NovoLoginForm(forms.Form):
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={
        'class': 'appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-t-md focus:outline-none focus:ring-blue-500 focus:border-blue-500 focus:z-10 sm:text-sm',
        'placeholder': 'Email',
        'id': 'id_email',
        'required': True,
    }))
    password = forms.CharField(label='Senha', widget=forms.PasswordInput(attrs={
        'class': 'appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-b-md focus:outline-none focus:ring-blue-500 focus:border-blue-500 focus:z-10 sm:text-sm',
        'placeholder': 'Senha',
        'id': 'id_password',
        'required': True,
    }))

    def clean(self):
        print("Clean do formulário executado")  # TESTE
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')
        logger.info(f"[LOGIN][FORM] Dados recebidos - email: {email}, password: {'***' if password else None}")
        if email and password:
            try:
                user_obj = User.objects.get(email=email)
                logger.info(f"[LOGIN][FORM] Usuário encontrado - username: {user_obj.username}, email: {user_obj.email}")
            except User.DoesNotExist:
                logger.error(f"[LOGIN][FORM] Usuário não encontrado para email: {email}")
                raise forms.ValidationError('Email ou senha inválidos.')
            user_auth = authenticate(request=self.request, username=user_obj.username, password=password)
            if not user_auth:
                logger.error(f"[LOGIN][FORM] Autenticação falhou para username: {user_obj.username}, email: {email}")
                raise forms.ValidationError('Email ou senha inválidos.')
            logger.info(f"[LOGIN][FORM] Autenticação bem-sucedida para username: {user_obj.username}, email: {email}")
            self.user = user_auth
        else:
            logger.warning(f"[LOGIN][FORM] Campos obrigatórios não preenchidos - email: {email}, password: {'***' if password else None}")
        return cleaned_data

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)

    def get_user(self):
        return getattr(self, 'user', None)


class LoginView(View):
    def get(self, request):
        logger.info(f"[LOGIN] GET - Usuário autenticado: {request.user.is_authenticated}")
        form = NovoLoginForm()
        return render(request, 'registration/login.html', {'form': form})

    def post(self, request):
        print("POST LoginView executado")  # TESTE
        logger.info(f"[LOGIN] POST - Tentativa de login para email: {request.POST.get('email')}")
        form = NovoLoginForm(request.POST, request=request)
        try:
            if form.is_valid():
                user = form.get_user()
                if user:
                    logger.info(f"[LOGIN] SUCESSO - Usuário autenticado: {getattr(user, 'email', getattr(user, 'username', ''))}")
                    login(request, user)
                    return redirect('dashboard')
                else:
                    logger.error(f"[LOGIN] FALHA - Usuário não encontrado após validação para email: {request.POST.get('email')}")
            else:
                logger.error(f"[LOGIN] FALHA - Formulário inválido para email: {request.POST.get('email')}. Erros: {form.errors}")
        except Exception as e:
            logger.exception(f"[LOGIN] EXCEÇÃO - Erro inesperado durante login: {str(e)}")
        return render(request, 'registration/login.html', {'form': form})
