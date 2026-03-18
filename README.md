# 🎯 Skill AntiGravity - Leitor de Fila de Chamados

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Maintained](https://img.shields.io/badge/maintained-yes-brightgreen.svg)

### 👨‍🏫 Visão do Especialista: O Problema da Fragmentação

Como professores e desenvolvedores experientes, sabemos que a maior dor em sistemas de suporte não é a falta de tickets, mas a **fragmentação da informação**. Em operações reais, como a da **Empresa Gestão Bit**, técnicos muitas vezes perdem tempo precioso alternando entre abas para entender qual é a verdadeira prioridade.

Esta Skill nasceu para ser o "olho clínico" do seu agente **AntiGravity**, consolidando filas heterogêneas em uma visão de comando única e priorizada.

---

## ✨ Diferenciais de Engenharia

- **Arquitetura Plug-and-Play (Adapter Pattern):** Não importa se seu legado usa MySQL ou se sua stack moderna roda em PostgreSQL. A camada de conexão abstrai a complexidade técnica para você.
- **Data Mapper Dinâmico:** Através do `config.yaml`, você mapeia os campos do seu banco de dados para a Skill. Isso significa **zero alteração de código** se o seu DBA decidir renomear `id_chamado` para `ticket_no`.
- **Heurística de Priorização:** A fila é ordenada por peso de criticidade + tempo de abertura (FIFO), garantindo que nada fique esquecido no fundo da fila.
- **Saída Visual Analítica:** Resumo executivo da saúde da fila para tomada de decisão imediata.

---

## 🏗️ Estrutura do Ecossistema

```text
skill-leitor-chamados/
├── database/
│   ├── conexao.py        # Gerenciamento agnóstico de drivers de banco
│   └── queries.py        # Abstração de queries SQL configuráveis
├── examples/
│   └── exemplo_uso.py    # Sandbox para validação rápida
├── skill_chamados.py     # Core da Skill (Interface AntiGravity)
├── config.yaml           # Mapeamento funcional e metadados
├── .env.example          # Template de segurança para credenciais
├── requirements.txt      # Dependências mínimas necessárias
└── README.md             # Documentação técnica e guia de projeto
```

---

## 🚀 Instalação e Setup

### 1. Clonagem e Dependências

```bash
# Clone o projeto
git clone https://github.com/JhonesSena/antigravity-skill-ticket-queue-reader.git
cd antigravity-skill-ticket-queue-reader

# Instale o ambiente
pip install -r requirements.txt
```

### 2. Configuração do "Cérebro"

A Skill é configurada no `config.yaml`. O ponto crucial aqui é o **mapeamento de campos**:

```yaml
campos:
  id: id_seu_banco
  titulo: assunto_chamado
  prioridade: nivel_urgencia
```

### 3. Variáveis Sensíveis

Copie o `.env.example` para `.env` e preencha suas credenciais de acesso ao banco. Nunca versione seu arquivo `.env`!

---

## 📊 Exemplo de Output no Terminal

```text
======================================================================
📋 FILA DE CHAMADOS - O QUE TEM PRA FAZER
======================================================================

📊 Resumo: 12 chamados | 🔴 3 URGENTE 🟠 4 ALTA 🟡 3 MEDIA 🔵 2 BAIXA 
----------------------------------------------------------------------

1. 🔴 [#1024] Servidor de Produção Offline (SLA Crítico)
   Cliente: Gestão Bit | Prioridade: URGENTE | Aberto: 2024-03-18 09:15

2. 🔴 [#1025] Falha no Processamento de Pagamentos
   Cliente: Loja XPTO | Prioridade: URGENTE | Aberto: 2024-03-18 10:30

...
🎯 PRÓXIMOS A ATENDER (Ordem de Atuação):
   → #1024: Servidor de Produção Offline (SLA Crítico)
   → #1025: Falha no Processamento de Pagamentos
```

---

## 📝 Lições Aprendidas e Boas Práticas

1. **Segurança:** Utilize sempre o arquivo `.env` para credenciais.
2. **Performance:** A query padrão filtra apenas chamados abertos. Em bancos com milhões de registros, certifique-se de ter índices nas colunas de `status` e `data_abertura`.
3. **Escalabilidade:** Para novos tipos de banco, basta adicionar o driver no `conexao.py`.

---

## 📄 Licença

Distribuído sob a licença MIT. Veja `LICENSE` para mais informações.

---
*Desenvolvido com ❤️ para a comunidade AntiGravity e Empresa Gestão Bit.*
