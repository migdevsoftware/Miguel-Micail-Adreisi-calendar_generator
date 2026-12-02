# Mini-projeto Calendário — Aluno B
# Ficheiro: grelha.py

import datetime
from config import LINHAS_EM_BRANCO


def grelha(ano, mes):
    """
    Constrói a grelha do calendário (semanas com separadores e números).
    Começa no domingo anterior ao dia 1 e termina no sábado após o último dia.
    """
    # Dia 1 do mês
    data = datetime.date(ano, mes, 1)

    # Recua até ao domingo anterior
    # weekday(): 0 = segunda-feira ... 6 = domingo
    while data.weekday() != 6:
        data -= datetime.timedelta(days=1)

    separador = ('+----------' * 7) + '+\n'
    linha_branco = ('|' + ' ' * 10) * 7 + '|\n'
    resultado = ''

    while True:
        # Separador do topo da semana
        resultado += separador

        # Linha com os números dos dias
        for _ in range(7):
            resultado += '|' + str(data.day).rjust(2) + ' ' * 8
            data += datetime.timedelta(days=1)
        resultado += '|\n'

        # Linhas em branco dentro de cada caixa
        resultado += linha_branco * LINHAS_EM_BRANCO

        # Se já saímos do mês, terminamos
        if data.month != mes:
            break

    # Separador final
    resultado += separador
    return resultado