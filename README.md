# OrganizaPro - Aplicativo de Organização Pessoal

Um aplicativo web completo para organização pessoal desenvolvido com Django e CSS personalizado, oferecendo funcionalidades avançadas de gerenciamento de tarefas, projetos e produtividade.

## 🚀 Funcionalidades

### ✅ Gerenciamento de Tarefas
- **Cadastro completo**: Título, descrição, datas de início e entrega
- **Sistema de prioridades**: Baixa, Média, Alta, Urgente
- **Etiquetas personalizadas**: Organização por categorias coloridas
- **Status de conclusão**: Marcar tarefas como concluídas
- **Filtros avançados**: Por projeto, prioridade, status e busca textual

### 📊 Dashboard Inteligente
- **Estatísticas em tempo real**: Total de tarefas, concluídas, taxa de conclusão
- **Alertas de prazo**: Tarefas próximas do vencimento e vencidas
- **Ações rápidas**: Acesso direto para criar tarefas e projetos
- **Resumo semanal**: Visão geral da produtividade

### 🎯 Projetos Complexos
- **Hierarquia de tarefas**: Organize atividades grandes em tarefas menores
- **Acompanhamento de progresso**: Visualize o andamento de cada projeto
- **Gestão integrada**: Tarefas vinculadas automaticamente aos projetos

### 🔐 Sistema de Autenticação
- **Registro de usuários**: Criação de contas seguras
- **Login/Logout**: Autenticação protegida
- **Sessões persistentes**: Mantenha-se logado com segurança

### 🎨 Interface Moderna
- **Design responsivo**: Funciona perfeitamente em desktop e mobile
- **UX/UI otimizada**: Interface intuitiva e fácil de usar
- **Cores e ícones**: Visual atrativo com Font Awesome
- **Feedback visual**: Mensagens de sucesso e erro claras

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 5.2.5
- **Frontend**: HTML5, CSS3 personalizado, JavaScript
- **Banco de dados**: SQLite (desenvolvimento)
- **Ícones**: Font Awesome 6.4.0
- **Calendário**: FullCalendar 6.1.8
- **Interatividade**: Alpine.js 3.x

## 📋 Requisitos do Sistema

- Python 3.11+
- Django 5.2+
- Navegador web moderno

## 🚀 Instalação e Configuração

### 1. Clone ou baixe o projeto
```bash
cd organizacao_pessoal
```

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv

# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Instale as dependências
```bash
pip install django pillow django-widget-tweaks
```

### 4. Execute as migrações
```bash
python manage.py migrate
```

### 5. Crie um superusuário (opcional)
```bash
python manage.py createsuperuser
```

### 6. Inicie o servidor
```bash
python manage.py runserver
```

### 7. Acesse o aplicativo
Abra seu navegador e vá para: `http://localhost:8000`

## 📱 Como Usar

### Primeiro Acesso
1. **Registre-se**: Clique em "Registrar" e crie sua conta
2. **Faça login**: Entre com suas credenciais
3. **Explore o dashboard**: Veja suas estatísticas iniciais

### Gerenciando Tarefas
1. **Criar tarefa**: Clique em "Nova Tarefa" no dashboard ou menu
2. **Preencher dados**: Título (obrigatório), descrição, datas, prioridade
3. **Adicionar etiquetas**: Organize por categorias (trabalho, pessoal, etc.)
4. **Salvar**: Sua tarefa aparecerá na lista

### Organizando com Projetos
1. **Criar projeto**: Acesse "Projetos" > "Novo Projeto"
2. **Vincular tarefas**: Ao criar tarefas, selecione o projeto
3. **Acompanhar progresso**: Veja o andamento no dashboard

### Usando Filtros
- **Busca textual**: Digite palavras-chave no campo de busca
- **Filtro por projeto**: Selecione um projeto específico
- **Filtro por prioridade**: Visualize apenas tarefas urgentes, por exemplo
- **Filtro por status**: Veja apenas pendentes ou concluídas

## 🗂️ Estrutura do Projeto

```
organizacao_pessoal/
├── organizacao_pessoal/          # Configurações do Django
│   ├── settings.py              # Configurações principais
│   ├── urls.py                  # URLs principais
│   └── wsgi.py                  # Configuração WSGI
├── tarefas/                     # App principal
│   ├── models.py                # Modelos de dados
│   ├── views.py                 # Lógica das views
│   ├── forms.py                 # Formulários
│   ├── urls.py                  # URLs do app
│   ├── admin.py                 # Configuração do admin
│   └── templates/               # Templates HTML
│       └── tarefas/
│           ├── base.html        # Template base
│           ├── home.html        # Página inicial
│           ├── dashboard.html   # Dashboard
│           ├── lista_tarefas.html # Lista de tarefas
│           └── criar_tarefa.html  # Formulário de criação
├── static/                      # Arquivos estáticos
│   └── css/
│       └── custom.css           # CSS personalizado
├── requirements.txt             # Dependências Python
└── manage.py                    # Script de gerenciamento Django
```

## 🎯 Modelos de Dados

### Tarefa
- **Título**: Nome da tarefa (obrigatório)
- **Descrição**: Detalhes adicionais
- **Data de início**: Quando começar
- **Data de entrega**: Prazo final
- **Prioridade**: Baixa, Média, Alta, Urgente
- **Status**: Pendente ou Concluída
- **Projeto**: Vinculação opcional
- **Etiquetas**: Múltiplas categorias
- **Usuário**: Proprietário da tarefa

### Projeto
- **Título**: Nome do projeto
- **Descrição**: Objetivo e detalhes
- **Data de início/fim**: Cronograma
- **Status**: Planejamento, Em andamento, Concluído
- **Usuário**: Proprietário do projeto

### Etiqueta
- **Nome**: Identificação da categoria
- **Cor**: Código hexadecimal para visualização
- **Usuário**: Proprietário da etiqueta

## 🔧 Personalização

### Adicionando Novas Etiquetas
1. Acesse o menu do usuário > "Gerenciar Etiquetas"
2. Crie etiquetas com nomes e cores personalizadas
3. Use nas tarefas para melhor organização

### Configurando Notificações
O sistema identifica automaticamente:
- Tarefas próximas do vencimento (próximos 3 dias)
- Tarefas vencidas
- Projetos com prazos críticos

### Customizando a Interface
- Edite `static/css/custom.css` para alterar cores e estilos
- Modifique templates em `tarefas/templates/` para layout
- Adicione novos ícones do Font Awesome conforme necessário

## 🚀 Funcionalidades Avançadas

### Dashboard Inteligente
- **Métricas em tempo real**: Atualização automática das estatísticas
- **Alertas visuais**: Destaque para tarefas urgentes
- **Ações rápidas**: Acesso direto às funções mais usadas

### Sistema de Filtros
- **Busca inteligente**: Procura em títulos e descrições
- **Múltiplos filtros**: Combine critérios para encontrar exatamente o que precisa
- **URLs persistentes**: Compartilhe filtros através de links

### Responsividade
- **Mobile-first**: Interface otimizada para smartphones
- **Tablet-friendly**: Experiência adaptada para tablets
- **Desktop completo**: Aproveita telas grandes eficientemente

## 🔒 Segurança

- **Autenticação obrigatória**: Todas as funcionalidades protegidas
- **Isolamento de dados**: Cada usuário vê apenas suas informações
- **Validação de formulários**: Proteção contra dados inválidos
- **CSRF Protection**: Proteção contra ataques cross-site

## 📈 Estatísticas e Relatórios

### Dashboard Principal
- Total de tarefas criadas
- Número de tarefas concluídas
- Taxa de conclusão percentual
- Projetos ativos

### Alertas Inteligentes
- Tarefas vencendo em 3 dias
- Tarefas já vencidas
- Projetos próximos do prazo

## 🎨 Temas e Cores

### Esquema de Cores
- **Azul (#2563eb)**: Elementos principais e navegação
- **Verde (#10b981)**: Sucesso e tarefas concluídas
- **Amarelo (#f59e0b)**: Alertas e prioridade média
- **Vermelho (#ef4444)**: Urgente e tarefas vencidas
- **Cinza (#6b7280)**: Textos secundários e elementos neutros

### Prioridades Visuais
- **Baixa**: Verde - Tranquila e sem pressa
- **Média**: Amarelo - Atenção moderada
- **Alta**: Laranja - Requer atenção
- **Urgente**: Vermelho - Ação imediata necessária

## 🚀 Próximas Funcionalidades

### Em Desenvolvimento
- [ ] Calendário interativo com FullCalendar
- [ ] Notificações por email
- [ ] Exportação de relatórios
- [ ] Integração com APIs externas
- [ ] Modo escuro/claro
- [ ] Aplicativo mobile (PWA)

### Melhorias Planejadas
- [ ] Gráficos de produtividade
- [ ] Colaboração em projetos
- [ ] Sincronização na nuvem
- [ ] Backup automático
- [ ] Temas personalizáveis

## 🤝 Contribuição

Este projeto foi desenvolvido como um sistema completo de organização pessoal. Para sugestões de melhorias:

1. Identifique a funcionalidade desejada
2. Descreva o comportamento esperado
3. Considere o impacto na experiência do usuário
4. Teste em diferentes dispositivos

## 📄 Licença

Este projeto é de uso educacional e demonstrativo, desenvolvido para showcasing de habilidades em Django e desenvolvimento web.

## 👨‍💻 Desenvolvedor

Desenvolvido com Django, CSS personalizado e boas práticas de UX/UI para criar uma experiência de usuário excepcional em organização pessoal.

---

**OrganizaPro** - Organize sua vida com simplicidade e eficiência! 🎯

