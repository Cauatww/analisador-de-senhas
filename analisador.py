"""Analisador de senhas.

Diz se uma senha é fraca, média ou forte e explica o que melhorar.
A senha não aparece na tela, não é salva e não sai do computador.

Uso:
    python analisador.py
"""

import getpass
import sys

TAMANHO_MINIMO = 8
TAMANHO_BOM = 15

# Amostra pequena de senhas muito usadas. Listas reais têm milhões.
SENHAS_COMUNS = {
    "123456", "12345678", "123456789", "password", "senha", "qwerty",
    "admin", "abc123", "iloveyou", "brasil", "flamengo", "corinthians",
    "mudar", "teste",
}

SEQUENCIAS = ("abcdefghijklmnopqrstuvwxyz", "01234567890", "qwertyuiop", "asdfghjkl")

# Trocas que os atacantes já conhecem: s3nh@ vira senha.
TROCAS = str.maketrans("@4301$5", "aaeoiss")


def eh_comum(senha):
    """Diz se a senha é uma das mais usadas, mesmo com disfarces simples."""
    minuscula = senha.lower()
    versoes = {
        minuscula,
        minuscula.rstrip("0123456789!#."),  # s3nh@2026 vira s3nh@
        minuscula.rstrip("0123456789!#.@$"),  # senha@123 vira senha
    }
    versoes |= {versao.translate(TROCAS) for versao in versoes}
    return bool(versoes & SENHAS_COMUNS)


def tem_sequencia(senha, tamanho=4):
    """Procura sequências como abcd, 1234 ou 4321."""
    senha = senha.lower()
    for sequencia in SEQUENCIAS:
        for texto in (sequencia, sequencia[::-1]):
            for inicio in range(len(texto) - tamanho + 1):
                if texto[inicio:inicio + tamanho] in senha:
                    return True
    return False


def analisar(senha):
    """Devolve o nível da senha e uma lista de dicas."""
    dicas = []
    grave = False

    if len(senha) < TAMANHO_MINIMO:
        grave = True
        dicas.append(f"Use pelo menos {TAMANHO_MINIMO} caracteres.")
    elif len(senha) < TAMANHO_BOM:
        dicas.append(f"Com {TAMANHO_BOM} caracteres ou mais, ela fica bem melhor.")

    if eh_comum(senha):
        grave = True
        dicas.append("Ela é uma das senhas mais usadas, ou quase igual a uma.")

    if len(set(senha)) < 5:
        grave = True
        dicas.append("Ela repete poucos caracteres. Varie mais.")

    if tem_sequencia(senha):
        dicas.append("Evite sequências como 1234, abcd ou qwerty.")

    if grave:
        return "FRACA", dicas
    if dicas:
        return "MÉDIA", dicas
    return "FORTE", dicas


def main():
    try:
        senha = getpass.getpass("Digite a senha (ela não aparece na tela): ")
    except (EOFError, KeyboardInterrupt):
        print("\nCancelado.")
        return 1
    if not senha:
        print("Nenhuma senha digitada.")
        return 1

    nivel, dicas = analisar(senha)
    print(f"\nNível: {nivel}")
    for dica in dicas:
        print(f"- {dica}")
    print("\nUse uma senha diferente em cada site e ative a verificação em duas etapas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
