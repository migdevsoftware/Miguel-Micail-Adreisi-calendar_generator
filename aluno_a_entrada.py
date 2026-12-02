# Mini-projeto Calendário — Aluno A
# Ficheiro: entrada.py

from config import MESES


def ano_valido(texto):
    """Devolve True se texto é um ano válido (número inteiro positivo)."""
    if not texto.isdecimal():
        return False          # 'abc' ou '' → nem sequer tenta converter
    ano = int(texto)
    return ano > 0


def mes_valido(texto):
    """Devolve True se texto é um mês válido (inteiro de 1 a 12)."""
    if not texto.isdecimal():
        return False
    mes = int(texto)
    return 1 <= mes <= 12


def pedir_ano():
    """Pede o ano ao utilizador até receber um valor válido."""
    while True:
        texto = input('> ')
        if ano_valido(texto):
            return int(texto)
        print('Escreve um ano válido, como 2029.')


def pedir_mes():
    """Pede o mês ao utilizador até receber um valor válido."""
    while True:
        texto = input('> ')
        if mes_valido(texto):
            return int(texto)
        print('Escreve um mês de 1 a 12, como 3 para março.')