from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Etiqueta(models.Model):
    """Modelo para etiquetas/tags de classificação"""
    nome = models.CharField(max_length=50, unique=True)
    cor = models.CharField(max_length=7, default='#3B82F6')  # Cor em hexadecimal
    criado_em = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Etiqueta'
        verbose_name_plural = 'Etiquetas'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Projeto(models.Model):
    """Modelo para projetos (atividades complexas)"""
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projetos')
    data_inicio = models.DateField(null=True, blank=True)
    data_fim = models.DateField(null=True, blank=True)
    concluido = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Projeto'
        verbose_name_plural = 'Projetos'
        ordering = ['-criado_em']
    
    def __str__(self):
        return self.titulo
    
    @property
    def progresso(self):
        """Calcula o progresso do projeto baseado nas tarefas concluídas"""
        total_tarefas = self.tarefas.count()
        if total_tarefas == 0:
            return 0
        tarefas_concluidas = self.tarefas.filter(concluida=True).count()
        return int((tarefas_concluidas / total_tarefas) * 100)
    
    @property
    def total_tarefas(self):
        """Retorna o total de tarefas do projeto"""
        return self.tarefas.count()
    
    @property
    def tarefas_concluidas(self):
        """Retorna o número de tarefas concluídas"""
        return self.tarefas.filter(concluida=True).count()


class Tarefa(models.Model):
    """Modelo principal para tarefas"""
    PRIORIDADE_CHOICES = [
        ('baixa', 'Baixa'),
        ('media', 'Média'),
        ('alta', 'Alta'),
        ('urgente', 'Urgente'),
    ]
    
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tarefas')
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name='tarefas', null=True, blank=True)
    etiquetas = models.ManyToManyField(Etiqueta, blank=True, related_name='tarefas')
    
    # Datas e horários
    data_inicio = models.DateField(null=True, blank=True)
    hora_inicio = models.TimeField(null=True, blank=True)
    data_entrega = models.DateField(null=True, blank=True)
    hora_entrega = models.TimeField(null=True, blank=True)
    data_conclusao = models.DateTimeField(null=True, blank=True)
    
    # Status e prioridade
    concluida = models.BooleanField(default=False)
    prioridade = models.CharField(max_length=10, choices=PRIORIDADE_CHOICES, default='media')
    
    # Timestamps
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Tarefa'
        verbose_name_plural = 'Tarefas'
        ordering = ['-criado_em']
    
    def __str__(self):
        return self.titulo
    
    def marcar_como_concluida(self):
        """Marca a tarefa como concluída e define a data de conclusão"""
        self.concluida = True
        self.data_conclusao = timezone.now()
        self.save()
    
    def desmarcar_conclusao(self):
        """Desmarca a tarefa como concluída"""
        self.concluida = False
        self.data_conclusao = None
        self.save()
    
    @property
    def prazo_vencido(self):
        """Verifica se o prazo da tarefa já venceu"""
        if self.data_entrega and not self.concluida:
            return timezone.now().date() > self.data_entrega
        return False
    
    @property
    def prazo_proximo(self):
        """Verifica se o prazo está próximo (3 dias ou menos)"""
        if self.data_entrega and not self.concluida:
            dias_restantes = (self.data_entrega - timezone.now().date()).days
            return 0 <= dias_restantes <= 3
        return False


class ChecklistItem(models.Model):
    """Modelo para itens de checklist dentro de uma tarefa"""
    tarefa = models.ForeignKey(Tarefa, on_delete=models.CASCADE, related_name='checklist_items')
    texto = models.CharField(max_length=200)
    concluido = models.BooleanField(default=False)
    ordem = models.PositiveIntegerField(default=0)
    criado_em = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Item do Checklist'
        verbose_name_plural = 'Itens do Checklist'
        ordering = ['ordem', 'criado_em']
    
    def __str__(self):
        return f"{self.tarefa.titulo} - {self.texto}"


class Notificacao(models.Model):
    """Modelo para notificações e lembretes"""
    TIPO_CHOICES = [
        ('lembrete', 'Lembrete'),
        ('prazo', 'Prazo Próximo'),
        ('vencido', 'Prazo Vencido'),
        ('projeto', 'Projeto'),
    ]
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notificacoes')
    tarefa = models.ForeignKey(Tarefa, on_delete=models.CASCADE, null=True, blank=True)
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, null=True, blank=True)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    titulo = models.CharField(max_length=200)
    mensagem = models.TextField()
    lida = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Notificação'
        verbose_name_plural = 'Notificações'
        ordering = ['-criado_em']
    
    def __str__(self):
        return f"{self.titulo} - {self.usuario.username}"
    
    def marcar_como_lida(self):
        """Marca a notificação como lida"""
        self.lida = True
        self.save()


class ConfiguracaoUsuario(models.Model):
    """Modelo para configurações personalizadas do usuário"""
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='configuracao')
    
    # Configurações de notificação
    notificacoes_email = models.BooleanField(default=True)
    notificacoes_push = models.BooleanField(default=True)
    lembrete_dias_antecedencia = models.PositiveIntegerField(default=1)
    
    # Configurações de interface
    tema_escuro = models.BooleanField(default=False)
    itens_por_pagina = models.PositiveIntegerField(default=10)
    
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Configuração do Usuário'
        verbose_name_plural = 'Configurações dos Usuários'
    
    def __str__(self):
        return f"Configurações de {self.usuario.username}"
