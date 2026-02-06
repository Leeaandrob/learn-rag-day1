"""
STEP 3: Chatbot com memória de conversa
========================================

OBJETIVO PEDAGÓGICO:
- Entender como manter contexto entre turnos
- Ver que o histórico é só uma lista de mensagens
- Preparação para entender RAG (contexto = memória)

CONCEITOS:
- Histórico de mensagens como lista
- Cada turno adiciona user + assistant
- O modelo "lembra" porque recebe tudo a cada chamada
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def chat(messages: list) -> str:
    """Envia mensagens e retorna resposta."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7
    )
    return response.choices[0].message.content


def main():
    print("=" * 50)
    print("STEP 3: Chatbot com memória")
    print("=" * 50)
    print("\nDigite 'sair' para encerrar")
    print("Digite 'historico' para ver as mensagens\n")

    # Histórico começa com instrução do sistema
    messages = [
        {
            "role": "system",
            "content": "Você é um assistente amigável. Responda de forma concisa."
        }
    ]

    while True:
        # Recebe input do usuário
        user_input = input("Você: ").strip()

        if user_input.lower() == "sair":
            print("\n👋 Até logo!")
            break

        if user_input.lower() == "historico":
            print("\n📜 Histórico de mensagens:")
            for i, msg in enumerate(messages):
                print(f"   {i}. [{msg['role']}]: {msg['content'][:50]}...")
            print()
            continue

        if not user_input:
            continue

        # Adiciona mensagem do usuário ao histórico
        messages.append({"role": "user", "content": user_input})

        # Chama a API com TODO o histórico
        response = chat(messages)

        # Adiciona resposta ao histórico
        messages.append({"role": "assistant", "content": response})

        print(f"\n🤖 Bot: {response}\n")

    # Mostra estatística final
    print(f"\n📊 Total de mensagens trocadas: {len(messages) - 1}")


if __name__ == "__main__":
    main()
