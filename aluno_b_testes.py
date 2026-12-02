# Mini-projeto Calendário — Aluno B
# Ficheiro: testes.py

import sys
import os

# Garante que os imports funcionam mesmo a partir de qualquer diretoria
sys.path.insert(0, os.path.dirname(__file__))

from config import MESES, DIAS, LINHAS_EM_BRANCO
from entrada import ano_valido, mes_valido
from grelha import grelha
from saida import cabecalho, guardar

print('A correr testes...')

# ─── Testes do Aluno A ───

assert ano_valido('2029') == True
assert ano_valido('0') == False
assert ano_valido('-5') == False
assert ano_valido('abc') == False
assert ano_valido('') == False

assert mes_valido('1') == True
assert mes_valido('12') == True
assert mes_valido('0') == False
assert mes_valido('13') == False
assert mes_valido('dez') == False

print('  Testes A: OK')

# ─── Testes do Aluno B ───

# Grelha de dezembro de 2029
g = grelha(2029, 12)
assert g.splitlines()[1].startswith('|25')        # começa com 25 de novembro
assert g.count('\n') == 31                         # 6 semanas × 5 linhas + separador final
assert len(g.splitlines()[0]) == 78                # largura total de uma linha

# Fevereiro de 2026 cabe em 4 semanas
assert grelha(2026, 2).count('\n') == 21           # 4 semanas × 5 + 1

# Ano bissexto
assert '29' in grelha(2028, 2)                     # 2028 é bissexto
assert '29' not in grelha(2027, 2)                 # 2027 não é bissexto

print('  Testes B: OK')

# ─── Testes do Aluno C ───

c = cabecalho(2029, 12)
assert c.count('\n') == 2
assert 'Dezembro 2029' in c
assert len(c.splitlines()[1]) == 77                # 7 dias × 11 caracteres

nome = guardar('teste', 2029, 12)
assert nome == 'calendario_2029_12.txt'
assert os.path.exists(nome)

print('  Testes C: OK')

print('Todos os testes passaram!')