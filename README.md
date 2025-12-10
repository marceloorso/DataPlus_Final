# DataPlus – Sistema de Gestão e Análise de Clientes
– UFCD10805 – 2025

Sistema completo de gestão e análise de dados de clientes desenvolvido em Python, cumprindo 100% dos requisitos funcionais (RF1–RF15) e não funcionais definidos.

### Funcionalidades principais
- Adicionar, editar, remover e pesquisar clientes
- Validação completa + prevenção de emails duplicados
- Importar/exportar CSV e JSON
- Estatísticas avançadas e relatórios em texto
- Dashboard web com gráficos interativos (Plotly)
- Arquitetura modular e escalável

Executar: `python main.py` → abre automaticamente no navegador em http://127.0.0.1:5000


DataPlus_Final/
├── main.py (dashboard Flask + menu)
├── README.md (descrição completa)
├── templates/index.html (página web)
├── models/
│   ├── __init__.py
│   ├── cliente.py (classe Cliente: nome, email, idade, cidade, NIF)
│   └── gestao_clientes.py (guardar, editar, remover, filtrar, pesquisar)
├── auxiliares/
│   ├── __init__.py
│   ├── validacao.py (validação email, idade, NIF; evitar duplicados)
│   ├── importar.py (CSV/JSON)
│   └── exportar.py (CSV/JSON)
├── analises/
│   ├── __init__.py
│   └── estatisticas.py (idade média, contagem por cidade, % emails válidos, relatórios texto)
└── uploads/ e exports/ (pastas para arquivos)
