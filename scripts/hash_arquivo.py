"""Calcula o hash SHA-256 de um arquivo.

Hash e uma "impressao digital" do conteudo: se um unico bit do arquivo
mudar, o hash muda por completo. E assim que conferimos se um download
chegou integro ou se um arquivo foi alterado.
"""

import hashlib
import sys
from pathlib import Path


def sha256_do_arquivo(caminho: Path) -> str:
    """Le o arquivo em blocos (sem carregar tudo na memoria) e gera o hash."""
    h = hashlib.sha256()
    with caminho.open("rb") as f:
        for bloco in iter(lambda: f.read(8192), b""):
            h.update(bloco)
    return h.hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 hash_arquivo.py caminho/do/arquivo [hash_esperado]")
        raise SystemExit(1)

    arquivo = Path(sys.argv[1])
    if not arquivo.is_file():
        print(f"Arquivo nao encontrado: {arquivo}")
        raise SystemExit(1)

    resultado = sha256_do_arquivo(arquivo)
    print(f"SHA-256 de {arquivo.name}:")
    print(resultado)

    if len(sys.argv) > 2:
        esperado = sys.argv[2].strip().lower()
        if resultado == esperado:
            print("\nOK: o hash confere. O arquivo esta integro.")
        else:
            print("\nATENCAO: o hash NAO confere. O arquivo pode ter sido alterado.")
