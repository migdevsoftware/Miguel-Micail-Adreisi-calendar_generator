# 📅 Gerador de Calendários em Equipa

Aplicação de linha de comandos (CLI) desenvolvida em **Python** que gera calendários mensais formatados em grelha ASCII, apresenta-os diretamente no terminal e exporta-os automaticamente para um ficheiro de texto (`.txt`).

---

## ✨ Funcionalidades

- **Validação interativa:** Garante que o ano inserido é um número inteiro positivo (`> 0`) e que o mês se encontra no intervalo válido (`1` a `12`).
- **Grelha semanal completa:** As semanas iniciam ao **Domingo** e terminam ao **Sábado**, preenchendo automaticamente os dias do mês anterior e do mês seguinte para manter o alinhamento visual.
- **Suporte a anos bissextos:** Cálculo exato das datas recorrendo ao módulo nativo `datetime`.
- **Exportação automática:** Guarda o calendário gerado num ficheiro com o formato `calendario_AAAA_MM.txt` (ex.: `calendario_2029_12.txt`) com codificação `UTF-8`.
- **Testes automatizados:** Inclui uma suite completa de testes com `assert` que verifica a validação de entradas, a dimensão da grelha e a exportação de ficheiros.

---

## 🛠️ Requisitos

- **Python 3.x**
- Nenhuma dependência externa é necessária (utiliza apenas as bibliotecas padrão `datetime`, `os` e `sys`).

---

## 🚀 Como Utilizar

1. **Clonar o repositório:**
   ```bash
   git clone https://github.com/SEU-UTILIZADOR/calendario-equipa.git
   cd calendario-equipa
   ```

2. **Executar o programa principal:**
   ```bash
   python calendario.py
   ```
   *(Em sistemas Linux ou macOS poderá ser necessário utilizar `python3 calendario.py`)*

3. **Introduzir os dados solicitados:**
   ```text
   Ano:
   > 2029
   Mês:
   > 12
   ```

### Exemplo de Saída

```text
                                Dezembro 2029                                 
..Domingo....Segunda.....Terça......Quarta......Quinta......Sexta......Sábado...
+----------+----------+----------+----------+----------+----------+----------+
|25        |26        |27        |28        |29        |30        | 1        |
|          |          |          |          |          |          |          |
|          |          |          |          |          |          |          |
|          |          |          |          |          |          |          |
+----------+----------+----------+----------+----------+----------+----------+
| 2        | 3        | 4        | 5        | 6        | 7        | 8        |
...
```
*(No final da execução, o ficheiro `calendario_2029_12.txt` será criado na raiz do projeto.)*

---

## 🧪 Executar os Testes

Para correr os testes unitários e validar o funcionamento de todos os módulos:

```bash
python testes.py
```

Saída esperada:
```text
A correr testes...
  Testes A: OK
  Testes B: OK
  Testes C: OK
Todos os testes passaram!
```

---

## 📂 Estrutura do Projeto

```text
calendario-equipa/
├── calendario.py   # Ponto de entrada e orquestração do programa principal
├── config.py       # Constantes imutáveis (nomes dos meses, dias e linhas em branco)
├── entrada.py      # Leitura e validação de dados introduzidos pelo utilizador
├── grelha.py       # Lógica de cálculo de datas e construção da grelha ASCII
├── saida.py        # Formatação do cabeçalho e exportação para ficheiro .txt
├── testes.py       # Testes unitários para validação de todos os módulos
├── .gitignore      # Ficheiros ignorados pelo Git (__pycache__, *.txt gerados)
└── README.md       # Documentação do projeto
```

---

## 👥 Equipa de Desenvolvimento

Projeto desenvolvido de forma modular e colaborativa:

| Responsável | Ficheiros | Responsabilidade |
| :--- | :--- | :--- |
| **Aluno A** | `config.py`, `entrada.py` | Definição de constantes e validação de entradas do utilizador |
| **Aluno B** | `grelha.py`, `testes.py` | Construção da grelha mensal ASCII e criação dos testes unitários |
| **Aluno C** | `saida.py`, `calendario.py` | Formatação do cabeçalho, gravação do ficheiro e fluxo principal |

---

## 📝 Licença

Este projeto foi desenvolvido para fins académicos e educativos.
