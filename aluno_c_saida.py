# Mini-projeto Calendário — Aluno C
# Ficheiro: saida.py

from config import MESES, DIAS


def cabecalho(ano, mes):
    """
    Devolve o cabeçalho do calendário com 2 linhas:
      1. Título centrado (ex: 'Dezembro 2029')
      2. Dias da semana separados por pontos
    """
    # Título: mês[mes - 1] porque os meses começam no índice 0
    titulo = (MESES[mes - 1] + ' ' + str(ano)).center(78) + '\n'

    # Linha dos dias: cada dia centrado em 11 caracteres com pontos
    linha_dias = ''
    for dia in DIAS:
        linha_dias += dia.center(11, '.')
    linha_dias += '\n'

    return titulo + linha_dias


def guardar(texto, ano, mes):
    """
    Guarda o calendário num ficheiro de texto e devolve o nome do ficheiro.
    """
    nome = 'calendario_{}_{}.txt'.format(ano, mes)
    with open(nome, 'w', encoding='utf-8') as ficheiro:
        ficheiro.write(texto)
    return nome