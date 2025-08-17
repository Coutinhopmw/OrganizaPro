from django import forms
from django.contrib.auth.models import User
from .models import Tarefa, Projeto, Etiqueta, ChecklistItem
from django import forms
from django.contrib.auth.models import User
from .models import Tarefa, Projeto, Etiqueta, ChecklistItem


class TarefaForm(forms.ModelForm):
    """Formulário para criação e edição de tarefas"""
    
    class Meta:
        model = Tarefa
        fields = [
            'titulo', 'descricao', 'projeto', 'etiquetas',
            'data_inicio', 'hora_inicio', 'data_entrega', 'hora_entrega', 'prioridade'
        ]
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Digite o título da tarefa'
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'rows': 4,
                'placeholder': 'Descreva a tarefa (opcional)'
            }),
            'projeto': forms.Select(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'
            }),
            'etiquetas': forms.CheckboxSelectMultiple(attrs={
                'class': 'space-y-2'
            }),
            'data_inicio': forms.DateInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'date'
            }),
            'hora_inicio': forms.TimeInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'time'
            }),
            'data_entrega': forms.DateInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'date'
            }),
            'hora_entrega': forms.TimeInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'time'
            }),
            'prioridade': forms.Select(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'
            }),
        }
        labels = {
            'titulo': 'Título',
            'descricao': 'Descrição',
            'projeto': 'Projeto',
            'etiquetas': 'Etiquetas',
            'data_inicio': 'Data de Início',
            'data_entrega': 'Data de Entrega',
            'prioridade': 'Prioridade',
        }
    
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            # Filtrar projetos apenas do usuário logado
            self.fields['projeto'].queryset = user.projetos.all()
            self.fields['projeto'].empty_label = "Selecione um projeto (opcional)"
            
            # Filtrar etiquetas apenas as que o usuário já usou
            self.fields['etiquetas'].queryset = Etiqueta.objects.filter(
                tarefas__usuario=user
            ).distinct()


class ProjetoForm(forms.ModelForm):
    """Formulário para criação e edição de projetos"""
    
    class Meta:
        model = Projeto
        fields = ['titulo', 'descricao', 'data_inicio', 'data_fim']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Digite o título do projeto'
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'rows': 4,
                'placeholder': 'Descreva o projeto (opcional)'
            }),
            'data_inicio': forms.DateInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'date'
            }),
            'data_fim': forms.DateInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'date'
            }),
        }
        labels = {
            'titulo': 'Título',
            'descricao': 'Descrição',
            'data_inicio': 'Data de Início',
            'data_fim': 'Data de Fim',
        }


class EtiquetaForm(forms.ModelForm):
    """Formulário para criação de etiquetas"""
    
    class Meta:
        model = Etiqueta
        fields = ['nome', 'cor']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Nome da etiqueta'
            }),
            'cor': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'color'
            }),
        }
        labels = {
            'nome': 'Nome',
            'cor': 'Cor',
        }


class ChecklistItemForm(forms.ModelForm):
    """Formulário para itens de checklist"""
    
    class Meta:
        model = ChecklistItem
        fields = ['texto', 'concluido']
        widgets = {
            'texto': forms.TextInput(attrs={
                'class': 'flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Item do checklist'
            }),
            'concluido': forms.CheckboxInput(attrs={
                'class': 'h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded'
            }),
        }


class FiltroTarefasForm(forms.Form):
    """Formulário para filtros de tarefas"""
    STATUS_CHOICES = [
        ('', 'Todas'),
        ('pendentes', 'Pendentes'),
        ('concluidas', 'Concluídas'),
    ]
    
    PRIORIDADE_CHOICES = [
        ('', 'Todas as prioridades'),
    ] + Tarefa.PRIORIDADE_CHOICES
    
    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'
        })
    )
    
    etiqueta = forms.ModelChoiceField(
        queryset=Etiqueta.objects.none(),
        required=False,
        empty_label="Todas as etiquetas",
        widget=forms.Select(attrs={
            'class': 'px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'
        })
    )
    
    projeto = forms.ModelChoiceField(
        queryset=Projeto.objects.none(),
        required=False,
        empty_label="Todos os projetos",
        widget=forms.Select(attrs={
            'class': 'px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'
        })
    )
    
    prioridade = forms.ChoiceField(
        choices=PRIORIDADE_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'
        })
    )
    
    busca = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
            'placeholder': 'Buscar tarefas...'
        })
    )
    
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields['etiqueta'].queryset = Etiqueta.objects.filter(
                tarefas__usuario=user
            ).distinct()
            self.fields['projeto'].queryset = user.projetos.all()


class FiltroProjetosForm(forms.Form):
    """Formulário para filtros de projetos"""
    STATUS_CHOICES = [
        ('', 'Todos'),
        ('andamento', 'Em Andamento'),
        ('concluidos', 'Concluídos'),
    ]
    
    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'
        })
    )
    
    busca = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
            'placeholder': 'Buscar projetos...'
        })
    )

