from django.contrib import admin
from .models import Etiqueta, Projeto, Tarefa, ChecklistItem, Notificacao, ConfiguracaoUsuario


@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cor', 'criado_em']
    search_fields = ['nome']
    list_filter = ['criado_em']


class ChecklistItemInline(admin.TabularInline):
    model = ChecklistItem
    extra = 1
    fields = ['texto', 'concluido', 'ordem']


@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'usuario', 'projeto', 'prioridade', 'concluida', 'data_entrega', 'criado_em']
    list_filter = ['concluida', 'prioridade', 'data_entrega', 'criado_em', 'etiquetas']
    search_fields = ['titulo', 'descricao']
    filter_horizontal = ['etiquetas']
    inlines = [ChecklistItemInline]
    date_hierarchy = 'data_entrega'
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('titulo', 'descricao', 'usuario', 'projeto')
        }),
        ('Classificação', {
            'fields': ('etiquetas', 'prioridade')
        }),
        ('Datas', {
            'fields': ('data_inicio', 'data_entrega')
        }),
        ('Status', {
            'fields': ('concluida', 'data_conclusao')
        }),
    )
    
    readonly_fields = ['data_conclusao']


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'usuario', 'concluido', 'progresso', 'total_tarefas', 'data_inicio', 'data_fim']
    list_filter = ['concluido', 'data_inicio', 'data_fim', 'criado_em']
    search_fields = ['titulo', 'descricao']
    date_hierarchy = 'data_inicio'
    
    def progresso(self, obj):
        return f"{obj.progresso}%"
    progresso.short_description = 'Progresso'


@admin.register(ChecklistItem)
class ChecklistItemAdmin(admin.ModelAdmin):
    list_display = ['tarefa', 'texto', 'concluido', 'ordem']
    list_filter = ['concluido', 'criado_em']
    search_fields = ['texto', 'tarefa__titulo']


@admin.register(Notificacao)
class NotificacaoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'usuario', 'tipo', 'lida', 'criado_em']
    list_filter = ['tipo', 'lida', 'criado_em']
    search_fields = ['titulo', 'mensagem']
    date_hierarchy = 'criado_em'


@admin.register(ConfiguracaoUsuario)
class ConfiguracaoUsuarioAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'notificacoes_email', 'notificacoes_push', 'tema_escuro']
    list_filter = ['notificacoes_email', 'notificacoes_push', 'tema_escuro']
    search_fields = ['usuario__username']
