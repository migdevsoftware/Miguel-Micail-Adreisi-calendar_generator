from config import MESES, DIAS, LINHAS_EM_BRANCO
from entrada import pedir_ano, pedir_mes
from grelha import grelha
from saida import cabecalho, guardar

def main():
    print('Ano:')
    ano = pedir_ano()
    print('Mês:')
    mes = pedir_mes()
    calendario = cabecalho(ano, mes) + grelha(ano, mes)
    print()
    print(calendario)
    nome = guardar(calendario, ano, mes)
    print('Guardado em ' + nome)

if __name__ == '__main__':
    main()
