# Boas práticas de senhas — minhas anotações

Estudando autenticação na graduação, juntei aqui o que mais importa:

## O que torna uma senha forte

- **Comprimento vence complexidade:** uma frase longa e única (ex.: quatro
  palavras aleatórias) é mais forte e mais fácil de lembrar do que
  `S3nh@!` curta.
- **Única por site:** se um serviço vazar, os outros continuam seguros.
  Reutilizar senha é o erro número um.
- **Nada de dados pessoais:** nome, data de nascimento e time de futebol
  estão nas primeiras listas de tentativa de qualquer atacante.

## Além da senha

- **Autenticação em dois fatores (2FA)** sempre que o serviço oferecer —
  de preferência por aplicativo autenticador, não por SMS.
- **Gerenciador de senhas** para não precisar decorar dezenas de senhas:
  você decora uma senha-mestra forte e ele cuida do resto.
- **Desconfiar de links de "redefinir senha"** recebidos por e-mail ou
  mensagem: ir direto ao site oficial digitando o endereço.

## Ligação com meus projetos

- O [Verificador de Senhas](https://github.com/Jamille-sc/Verificador-de-Senhas)
  avalia força, senhas comuns e entropia direto no navegador.
- O [`gerador_senhas.py`](../scripts/gerador_senhas.py) gera senhas com
  aleatoriedade segura (`secrets`), sem salvar nada.
