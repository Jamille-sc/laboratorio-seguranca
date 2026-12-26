"""Gerador de senhas fortes.

Usa o modulo `secrets`, feito para aleatoriedade segura (o `random` comum
e previsivel e nao deve ser usado para senhas). A senha gerada nunca e
salva em arquivo nem enviada para lugar nenhum: ela so aparece no terminal.
"""

import secrets
import string


def gerar_senha(comprimento: int = 16) -> str:
    """Gera uma senha com maiusculas, minusculas, numeros e simbolos."""
    alfabeto = string.ascii_letters + string.digits + "!@#$%&*+-_=?"
    while True:
        senha = "".join(secrets.choice(alfabeto) for _ in range(comprimento))
        # Garante pelo menos um caractere de cada tipo.
        if (
            any(c.islower() for c in senha)
            and any(c.isupper() for c in senha)
            and any(c.isdigit() for c in senha)
            and any(c in "!@#$%&*+-_=?" for c in senha)
        ):
            return senha


if __name__ == "__main__":
    try:
        tamanho = int(input("Comprimento da senha (minimo 12) [16]: ") or 16)
    except ValueError:
        tamanho = 16
    tamanho = max(tamanho, 12)
    print("\nSenha gerada:", gerar_senha(tamanho))
    print("Guarde em um gerenciador de senhas. Nao reutilize em outros sites.")
