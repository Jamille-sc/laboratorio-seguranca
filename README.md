# Laboratório de Segurança 🔐

Estudos práticos de **segurança cibernética** com **Python**, feitos durante
a graduação em Engenharia de Segurança Cibernética. Cada script aqui é um
experimento pequeno e comentado, para aprender fazendo — e documentar o que
aprendi no caminho.

## Scripts

| Script | O que faz | Conceitos |
|---|---|---|
| [`scripts/gerador_senhas.py`](scripts/gerador_senhas.py) | Gera senhas fortes com o módulo `secrets` | Aleatoriedade segura, entropia |
| [`scripts/hash_arquivo.py`](scripts/hash_arquivo.py) | Calcula o SHA-256 de um arquivo e confere integridade | Hash, integridade de dados |

## Anotações

- [`anotacoes/boas-praticas-de-senhas.md`](anotacoes/boas-praticas-de-senhas.md) —
  o que aprendi estudando senhas fortes e autenticação.

## Como rodar

```bash
python3 scripts/gerador_senhas.py
python3 scripts/hash_arquivo.py caminho/do/arquivo
```

Sem dependências externas — só a biblioteca padrão do Python.

## Autora

**Jamille Santos** — Segurança Cibernética & TI
Estudante de Engenharia de Segurança Cibernética · São Paulo/SP
[GitHub](https://github.com/Jamille-sc) · [LinkedIn](https://www.linkedin.com/in/jamille-santos/)
