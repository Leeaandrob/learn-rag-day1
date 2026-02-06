"""
STEP 2: Entendendo os parâmetros da API
========================================

OBJETIVO PEDAGÓGICO:
- Entender temperature (criatividade vs determinismo)
- Entender max_tokens (limite de resposta)
- Ver na prática a diferença

CONCEITOS:
- temperature: 0 = determinístico, 1+ = criativo
- max_tokens: limite de tokens na resposta
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def call_with_params(prompt: str, temperature: float, max_tokens: int) -> str:
    """Faz chamada com parâmetros específicos."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content


def main():
    print("=" * 50)
    print("STEP 2: Comparando parâmetros")
    print("=" * 50)

    prompt = "Invente um nome para uma startup de IA"

    # TESTE 1: Temperature baixa (determinístico)
    print("\n🧊 Temperature = 0 (determinístico)")
    print("   Mesma pergunta 3x, espera-se respostas iguais:\n")
    for i in range(3):
        resp = call_with_params(prompt, temperature=0, max_tokens=20)
        print(f"   {i+1}. {resp}")

    # TESTE 2: Temperature alta (criativo)
    print("\n🔥 Temperature = 1.5 (criativo)")
    print("   Mesma pergunta 3x, espera-se respostas diferentes:\n")
    for i in range(3):
        resp = call_with_params(prompt, temperature=1.5, max_tokens=20)
        print(f"   {i+1}. {resp}")

    # TESTE 3: max_tokens
    print("\n📏 Efeito do max_tokens:")
    prompt2 = "Explique o que é machine learning"

    print(f"\n   max_tokens=10:")
    resp = call_with_params(prompt2, temperature=0, max_tokens=10)
    print(f"   '{resp}'")

    print(f"\n   max_tokens=50:")
    resp = call_with_params(prompt2, temperature=0, max_tokens=50)
    print(f"   '{resp}'")

    print("\n💡 DICA: Use temperature=0 para tarefas determinísticas (RAG, código)")
    print("   Use temperature>0.7 para tarefas criativas (brainstorm, escrita)")


if __name__ == "__main__":
    main()
