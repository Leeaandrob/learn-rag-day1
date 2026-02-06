"""
STEP 5: RAG CLI Interativo - AI Engineering Academy
=====================================================

OBJETIVO PEDAGÓGICO:
- Juntar tudo: chatbot + RAG
- Sistema completo e funcional
- Base para projetos reais

CONCEITOS:
- Loop de conversa com RAG
- Mostrar o contexto usado (transparência)
- Combina step3 (chat) + step4 (RAG)
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Base de conhecimento - AI Engineering Academy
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
    "Todas as aulas têm gravações disponíveis para revisão posterior.",
    "Em março: curso de Fundamentos Python + LLM APIs.",
    "Em abril: curso de Prompt Engineering + System Design.",
    "Em maio: curso de FastAPI + Backend Profissional.",
    "Em junho: curso de RAG Avançado + Otimização.",
    "Em julho: curso de Multi-Agent Systems.",
    "Em agosto: curso de Observabilidade & Production-Ready.",
    "Em setembro: curso de DevOps & Cloud Production.",
]


def retrieve(query: str, top_k: int = 3) -> list[str]:
    """Busca os top_k documentos mais relevantes."""
    scores = []
    query_words = set(word for word in query.lower().split() if len(word) > 3)

    for doc in KNOWLEDGE_BASE:
        doc_words = set(doc.lower().split())
        score = len(query_words & doc_words)
        scores.append((score, doc))

    scores.sort(reverse=True, key=lambda x: x[0])
    return [doc for _, doc in scores[:top_k]]


def ask_with_rag(query: str, show_context: bool = True) -> str:
    """Executa o pipeline RAG completo."""
    context = retrieve(query)

    if show_context:
        print("\n📚 Contexto recuperado:")
        for i, doc in enumerate(context, 1):
            print(f"   {i}. {doc}")

    context_text = "\n".join(f"- {doc}" for doc in context)

    messages = [
        {
            "role": "system",
            "content": f"""Você é o assistente virtual da AI Engineering Academy.
Responda com base APENAS no contexto abaixo.
Seja direto e útil. Se não souber, diga claramente.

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
    print("🎓 AI Engineering Academy Assistant (RAG)")
    print("=" * 50)
    print("\nPergunte sobre cursos, mentores, formato, etc.")
    print("Comandos: 'sair' | 'docs' (ver base)\n")

    while True:
        query = input("Você: ").strip()

        if query.lower() == "sair":
            print("\n👋 Até a próxima aula!")
            break

        if query.lower() == "docs":
            print("\n📄 Base de conhecimento:")
            for i, doc in enumerate(KNOWLEDGE_BASE, 1):
                print(f"   {i:2}. {doc}")
            print()
            continue

        if not query:
            continue

        answer = ask_with_rag(query)
        print(f"\n💬 Resposta: {answer}\n")


if __name__ == "__main__":
    main()
