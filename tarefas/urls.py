from django.urls import path
from . import views

urlpatterns = [
    # Página inicial
    path('', views.home, name='home'),
    # Autenticação
    path('registro/', views.registro, name='registro'),
    path('login/', views.LoginView.as_view(), name='login'),
    # Dashboard
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    # Tarefas
    path('tarefas/', views.ListaTarefasView.as_view(), name='lista_tarefas'),
    path('tarefas/criar/', views.CriarTarefaView.as_view(), name='criar_tarefa'),
    path('tarefas/<int:pk>/', views.DetalheTarefaView.as_view(), name='detalhe_tarefa'),
    path('tarefas/<int:tarefa_id>/editar/', views.EditarTarefaView.as_view(), name='editar_tarefa'),
    path('tarefas/<int:tarefa_id>/excluir/', views.ExcluirTarefaView.as_view(), name='excluir_tarefa'),
    path('tarefas/<int:tarefa_id>/toggle/', views.ToggleTarefaView.as_view(), name='toggle_tarefa'),
    # Projetos
    path('projetos/', views.ListaProjetosView.as_view(), name='lista_projetos'),
    path('projetos/criar/', views.CriarProjetoView.as_view(), name='criar_projeto'),
    path('projetos/<int:pk>/', views.DetalheProjetoView.as_view(), name='detalhe_projeto'),
    path('projetos/<int:projeto_id>/editar/', views.EditarProjetoView.as_view(), name='editar_projeto'),
    path('projetos/<int:projeto_id>/excluir/', views.ExcluirProjetoView.as_view(), name='excluir_projeto'),
    # Calendário
    path('calendario/', views.CalendarioView.as_view(), name='calendario'),
    # Etiquetas
    path('etiquetas/', views.GerenciarEtiquetasView.as_view(), name='gerenciar_etiquetas'),
    # Notificações
    path('notificacoes/', views.NotificacoesView.as_view(), name='notificacoes'),
]

