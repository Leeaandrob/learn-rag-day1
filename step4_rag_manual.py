"""
STEP 4: RAG Manual - Entendendo o conceito
==========================================

OBJETIVO PEDAGÓGICO:
- Mostrar RAG na forma mais simples possível
- Sem vetores, sem banco, só strings
- Entender: RETRIEVAL → AUGMENTED → GENERATION

CONCEITOS:
- Base de conhecimento = lista de strings
- Retrieval = busca simples por palavra-chave
- Augmented = injetar contexto no prompt
- Generation = LLM responde com base no contexto
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# BASE DE CONHECIMENTO - AI Engineering Academy
KNOWLEDGE_BASE = [
    "A AI Engineering Academy é uma plataforma de educação em engenharia de IA.",
    "A academia oferece uma jornada de 8 meses em 2026 para formação de AI Engineers.",
    "Os mentores são Gabriel Chaves (AI Engineer) e Leandro Barbosa (CTO & Lead Engineer).",
    "Gabriel Chaves é especialista em LLMs, RAG e sistemas multi-agentes.",
    "Leandro Barbosa tem experiência em sistemas distribuídos e infraestrutura de IA.",
    "O primeiro curso é RAG Completo: Do Zero ao Deploy, disponível em fevereiro.",
    "O curso de RAG tem 4 semanas, com encontros semanais de 2 horas ao vivo.",
    "O formato é mentoria ao vivo com turmas reduzidas e suporte contínuo.",
    "Pré-requisitos: Python básico, familiaridade com APIs e Git/GitHub.",
    "Não é necessário experiência prévia com LLMs para participar.",
    "O curso ensina: OpenAI, arquitetura RAG, chunking, embeddings e vector databases.",
    "Tecnologias usadas: Python, OpenAI SDK, Cloudflare Pages e Render para deploy.",
    "Em março terá o curso de Fundamentos Python + LLM APIs.",
    "Em julho terá o curso de Multi-Agent Systems.",
    "Em agosto terá o curso de Observabilidade & Production-Ready.",
]


def retrieve(query: str) -> list[str]:
    """
    RETRIEVAL: Busca documentos relevantes.
    Versão simplificada: busca por palavras-chave.
    """
    query_lower = query.lower()
    relevant = []

    for doc in KNOWLEDGE_BASE:
        for word in query_lower.split():
            if len(word) > 3 and word in doc.lower():
                relevant.append(doc)
                break

    return relevant if relevant else KNOWLEDGE_BASE[:2]


def generate_with_context(query: str, context: list[str]) -> str:
    """AUGMENTED + GENERATION: monta prompt e gera resposta."""
    context_text = "\n".join(f"- {doc}" for doc in context)

    messages = [
        {
            "role": "system",
            "content": f"""Você é o assistente da AI Engineering Academy.
Responda APENAS com base no contexto fornecido.
Se não souber, diga que não tem essa informação.

CONTEXTO:
{context_text}"""
        },
        {"role": "user", "content": query}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0
    )
    return response.choices[0].message.content


def main():
    print("=" * 50)
    print("STEP 4: RAG Manual - AI Engineering Academy")
    print("=" * 50)

    queries = [
        "Quem são os mentores da academia?",
        "Qual o primeiro curso disponível?",
        "Preciso saber LLM para fazer o curso?",
        "Tem curso de Kubernetes?",  # Não está na base
    ]

    for query in queries:
        print(f"\n❓ Pergunta: {query}")
        context = retrieve(query)
        print(f"📚 Contexto: {len(context)} docs encontrados")
        answer = generate_with_context(query, context)
        print(f"💬 Resposta: {answer}")


if __name__ == "__main__":
    main()
