# Analisador de senhas

Programa em Python que diz se uma senha é fraca, média ou forte e explica o que melhorar.

A senha não aparece na tela, não é salva e não sai do computador. Usa só a biblioteca padrão do Python.

## Como usar

```
python analisador.py
```

Exemplo com a senha `Senha123!`:

```
Nível: FRACA
- Com 15 caracteres ou mais, ela fica bem melhor.
- Ela é uma das senhas mais usadas, ou quase igual a uma.
```

## O que ele confere

- **Tamanho:** menos de 8 caracteres é fraca; o ideal são 15 ou mais.
- **Senhas comuns:** reconhece também disfarces simples, como `s3nh@2026`.
- **Repetição:** `aaaaaaaa` é longa, mas fácil de adivinhar.
- **Sequências:** `1234`, `abcd`, `qwerty`.

O programa não exige símbolos nem maiúsculas, porque uma frase longa costuma ser melhor que uma senha curta e complicada.

## Testes

```
python -m unittest
```

## Limites

- A lista de senhas comuns é só uma amostra pequena.
- Ele não sabe se a senha já vazou nem se usa dados pessoais, como nome ou data de nascimento.
- "FORTE" quer dizer que passou nestas regras, não que é impossível de descobrir.

## Sobre

Projeto de estudo de Python e cibersegurança.
