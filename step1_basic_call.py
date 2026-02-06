"""
STEP 1: Primeira chamada à API da OpenAI
=========================================

OBJETIVO PEDAGÓGICO:
- Entender a estrutura básica de uma chamada
- Ver o formato de mensagens (role + content)
- Executar e ver o resultado

CONCEITOS:
- client.chat.completions.create()
- messages: lista de dicts com role e content
- roles: system, user, assistant
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Carrega variáveis do arquivo .env
load_dotenv()

# Inicializa o cliente da OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def main():
    print("=" * 50)
    print("STEP 1: Primeira chamada à API")
    print("=" * 50)

    # Estrutura de mensagens: lista de dicionários
    # Cada mensagem tem um "role" e um "content"
    messages = [
        {
            "role": "system",  # Instrução para o modelo
            "content": "Você é um assistente que responde de forma breve."
        },
        {
            "role": "user",  # Pergunta do usuário
            "content": "O que é Python em uma frase?"
        }
    ]

    print("\n📤 Enviando pergunta: 'O que é Python em uma frase?'\n")

    # Faz a chamada à API
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # Modelo rápido e barato
        messages=messages
    )

    # Extrai a resposta
    # response.choices[0] = primeira escolha
    # .message.content = conteúdo da mensagem
    answer = response.choices[0].message.content

    print("📥 Resposta:")
    print(f"   {answer}")

    # Mostra metadados úteis
    print(f"\n📊 Tokens usados: {response.usage.total_tokens}")
    print(f"   - Prompt: {response.usage.prompt_tokens}")
    print(f"   - Resposta: {response.usage.completion_tokens}")


if __name__ == "__main__":
    main()
