# RAG Day 1 - Fundamentos de RAG para AI Engineers

> **AI Engineering Academy** - Curso: Do Zero ao Deploy
> Aula 1: Fundamentos de RAG (1 hora)

---

## 🎯 Objetivo da Aula

Ao final desta aula você vai:

1. Entender como funciona a API da OpenAI
2. Saber a diferença entre `temperature` e `max_tokens`
3. Construir um chatbot com memória de conversa
4. Entender o conceito de RAG na prática
5. Criar seu primeiro sistema RAG funcional

---

## 📋 Pré-requisitos

- Python básico (funções, listas, dicionários)
- Familiaridade com terminal
- Conta na OpenAI com API key

---

## 🚀 Setup (5 minutos)

```bash
# 1. Clone ou acesse o diretório
cd rag_day1

# 2. Crie o ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure sua API key
cp .env.example .env
# Edite o arquivo .env e coloque sua OPENAI_API_KEY
```

---

## 📚 Conceitos que Vamos Aprender

### 1. Como funciona uma chamada à API

```
┌─────────────────┐
│   Seu código    │
│   (Python)      │
└────────┬────────┘
         │ messages = [...]
         ▼
┌─────────────────┐
│   OpenAI API    │
│   (gpt-4o-mini) │
└────────┬────────┘
         │ response
         ▼
┌─────────────────┐
│    Resposta     │
│    do modelo    │
└─────────────────┘
```

### 2. Os 3 Roles das Mensagens

| Role | Quem fala | Para que serve |
|------|-----------|----------------|
| `system` | Você (dev) | Define o comportamento do modelo |
| `user` | Usuário | Perguntas e comandos |
| `assistant` | Modelo | Respostas anteriores (memória) |

```python
messages = [
    {"role": "system", "content": "Você é um assistente útil."},
    {"role": "user", "content": "Olá!"},
    {"role": "assistant", "content": "Olá! Como posso ajudar?"},
    {"role": "user", "content": "Qual seu nome?"}
]
```

### 3. Parâmetros Importantes

| Parâmetro | O que faz | Quando usar |
|-----------|-----------|-------------|
| `temperature=0` | Respostas determinísticas | RAG, código, dados |
| `temperature=1+` | Respostas criativas | Brainstorm, escrita |
| `max_tokens` | Limita tamanho da resposta | Controle de custo |

### 4. O que é RAG?

**R**etrieval **A**ugmented **G**eneration

O modelo não sabe tudo. RAG resolve isso injetando conhecimento externo no prompt.

```
SEM RAG:
┌──────────┐     ┌─────────┐
│ Pergunta │ ──▶ │   LLM   │ ──▶ "Não sei" ou alucinação
└──────────┘     └─────────┘

COM RAG:
┌──────────┐     ┌───────────┐     ┌─────────┐
│ Pergunta │ ──▶ │ RETRIEVAL │ ──▶ │   LLM   │ ──▶ Resposta precisa
└──────────┘     └─────┬─────┘     └────▲────┘
                       │                │
                       ▼                │
                 ┌───────────┐          │
                 │   Base de │──────────┘
                 │Conhecimento│  (contexto)
                 └───────────┘
```

### 5. As 3 Etapas do RAG

```
┌─────────────────────────────────────────────────────────┐
│                      PIPELINE RAG                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  1. RETRIEVAL (Recuperação)                             │
│     ├─ Recebe a pergunta do usuário                     │
│     ├─ Busca documentos relevantes na base              │
│     └─ Retorna os top K documentos                      │
│                         │                                │
│                         ▼                                │
│  2. AUGMENTED (Aumentado)                               │
│     ├─ Pega os documentos encontrados                   │
│     ├─ Monta o prompt: contexto + pergunta              │
│     └─ Injeta conhecimento no system message            │
│                         │                                │
│                         ▼                                │
│  3. GENERATION (Geração)                                │
│     ├─ Envia prompt aumentado para o LLM                │
│     ├─ Modelo responde baseado no contexto              │
│     └─ Retorna resposta fundamentada                    │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 🗂️ Estrutura da Aula

| # | Arquivo | O que aprende | Tempo |
|---|---------|---------------|-------|
| 1 | `step1_basic_call.py` | Primeira chamada à API | 10 min |
| 2 | `step2_params_demo.py` | Temperature e max_tokens | 10 min |
| 3 | `step3_chatbot_cli.py` | Chatbot com memória | 15 min |
| 4 | `step4_rag_manual.py` | RAG conceitual | 15 min |
| 5 | `step5_rag_cli.py` | RAG interativo completo | 10 min |

---

## 📝 Step by Step

### Step 1: Primeira Chamada

```bash
python step1_basic_call.py
```

**Aprenda:**
- Estrutura básica de `messages`
- Como extrair a resposta: `response.choices[0].message.content`
- Metadados: tokens usados

---

### Step 2: Parâmetros

```bash
python step2_params_demo.py
```

**Aprenda:**
- `temperature=0`: mesma pergunta = mesma resposta
- `temperature=1.5`: mesma pergunta = respostas diferentes
- `max_tokens`: limita o tamanho da resposta

**💡 Regra prática:**
- RAG/código → `temperature=0`
- Criatividade → `temperature=0.7+`

---

### Step 3: Chatbot com Memória

```bash
python step3_chatbot_cli.py
```

**Aprenda:**
- O modelo NÃO tem memória entre chamadas
- "Memória" = enviar histórico completo a cada chamada
- Role `assistant` = mostrar pro modelo o que ele já disse

**Comandos:**
- Digite qualquer pergunta
- `historico` - ver as mensagens acumuladas
- `sair` - encerrar

---

### Step 4: RAG Manual

```bash
python step4_rag_manual.py
```

**Aprenda:**
- Base de conhecimento = lista de strings
- Retrieval = busca por palavras-chave (simplificado)
- Augmented = injetar contexto no prompt
- Generation = LLM responde com base no contexto

**Observe:**
- Perguntas sobre a academia → respostas precisas
- Perguntas fora da base → "não tenho essa informação"

---

### Step 5: RAG Interativo

```bash
python step5_rag_cli.py
```

**Aprenda:**
- Sistema RAG completo e funcional
- Transparência: mostra qual contexto foi usado
- Base real: informações da AI Engineering Academy

**Comandos:**
- Faça perguntas sobre a academia
- `docs` - ver toda a base de conhecimento
- `sair` - encerrar

**Experimente perguntar:**
```
Quem são os mentores?
Preciso saber LLM para participar?
Qual o formato das aulas?
Tem curso de Kubernetes?  ← não está na base
```

---

## 🧠 Conceitos-Chave para Lembrar

### Por que RAG funciona?

```python
# SEM RAG - modelo alucina ou não sabe
messages = [
    {"role": "user", "content": "Quem são os mentores da academia?"}
]
# Resposta: inventada ou "não sei"

# COM RAG - modelo tem contexto
messages = [
    {"role": "system", "content": """
        CONTEXTO:
        - Os mentores são Gabriel Chaves e Leandro Barbosa.
        - Gabriel é especialista em LLMs e RAG.
    """},
    {"role": "user", "content": "Quem são os mentores da academia?"}
]
# Resposta: precisa e fundamentada
```

### A "mágica" é só injeção de texto

```
RAG não é mágico. É só:
1. Buscar texto relevante
2. Colar no prompt
3. Pedir pro modelo usar aquele texto
```

### Limitações do nosso RAG simplificado

| Nossa versão | Versão produção |
|--------------|-----------------|
| Busca por palavra-chave | Busca semântica (embeddings) |
| Lista de strings | Vector database |
| Poucos documentos | Milhões de documentos |
| Sem chunking | Chunking inteligente |

> Na próxima aula veremos embeddings e busca semântica!

---

## 🔗 Próximos Passos

1. **Experimente** modificar a base de conhecimento
2. **Teste** perguntas que estão e não estão na base
3. **Observe** como o contexto afeta as respostas

---

## 📖 Recursos

- [OpenAI API Docs](https://platform.openai.com/docs)
- [OpenAI Cookbook](https://cookbook.openai.com)
- [AI Engineering Academy](https://ai-engineering.academy/pt-br/)

---

> **AI Engineering Academy** | Do Zero ao Deploy
> Mentores: Gabriel Chaves & Leandro Barbosa
