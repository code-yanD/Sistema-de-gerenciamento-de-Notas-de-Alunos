# Gerenciador de Notas de Alunos

Sistema desenvolvido em **Python** para cadastro de alunos, lançamento de notas, cálculo automático da média e exibição de um resumo da turma.

Este projeto foi desenvolvido como **avaliação do 1º período** da graduação em **Análise e Desenvolvimento de Sistemas**, com o objetivo de praticar os fundamentos da linguagem Python e da lógica de programação.

---

##  Funcionalidades

- Cadastro de múltiplos alunos.
- Validação do nome do aluno.
- Validação das notas (0 a 10).
- Cálculo automático da média.
- Classificação do aluno em:
  -  Aprovado
  -  Recuperação
  -  Reprovado
- Exibição de um resumo da turma em formato tabular.

---

## Tecnologias utilizadas

- Python 3

---

## Como executar

1. Clone este repositório:

```bash
git clone https://github.com/code-yanD/gerenciador-de-notas.git
```

2. Acesse a pasta do projeto:

```bash
cd gerenciador-de-notas
```

3. Execute o programa:

```bash
python main.py
```

---

## Exemplo de execução

```text
Quantos alunos serão cadastrados? 2

Qual o nome do aluno? Ana
Qual foi a primeira nota? 8
Qual foi a segunda nota? 7
Qual foi a terceira nota? 9

Qual o nome do aluno? João
Qual foi a primeira nota? 5
Qual foi a segunda nota? 4
Qual foi a terceira nota? 6

..:: Resumo da turma ::..

Nome       Nota 1  Nota 2  Nota 3  Média   Situação

Ana        8.0     7.0     9.0     8.00    Aprovado
João       5.0     4.0     6.0     5.00    Recuperação
```

---

## Conceitos praticados

Durante o desenvolvimento deste projeto foram utilizados conceitos fundamentais de programação, como:

- Variáveis
- Estruturas condicionais (`if`, `elif`, `else`)
- Laços de repetição (`for` e `while`)
- Funções nativas do Python
- Listas
- Dicionários
- Validação de dados
- Manipulação de strings
- Formatação de saída no terminal

---

##  Status

✅ Projeto concluído.
