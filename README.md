# Sistema Especialista

Aplicação desenvolvida em **Python** que implementa um **Sistema Especialista** baseado em regras, permitindo a criação, carregamento, validação e consulta de uma Base de Conhecimento (*Knowledge Base*) para tomada de decisões ou diagnósticos.

## Visão Geral

O projeto separa a gestão da base de conhecimento da execução do motor de inferência, possibilitando construir regras estruturadas, carregá-las em memória e executar consultas interativas com o usuário.

### Funcionalidades

- **Construção da Base de Conhecimento (`make_kb.py`):** Define e estrutura os fatos, perguntas e regras lógicas do domínio.
- **Carregamento da Base (`load_kb.py`):** Lê e disponibiliza a base de conhecimento para o sistema.
- **Motor de Inferência (`sistema_especialista.py`):** Conduz a interação com o usuário, avalia as respostas e aplica as regras para chegar a uma conclusão.
- **Validação e Testes (`test_kb.py`):** Verifica a integridade e o funcionamento das regras cadastradas na base de conhecimento.

## Estrutura do Projeto

```text
Sistema-Especialista/
├── load_kb.py                # Carregamento e leitura da base de conhecimento
├── make_kb.py                # Criação e definição das regras e fatos da base
├── sistema_especialista.py   # Aplicação principal e motor de inferência
└── test_kb.py                # Testes e validação da base de conhecimento
```
# Requisitos
Esse projeto depende da biblioteca **experta** do Python.
```cmd
pip install experta
```
---
Para versões do Python 3.3 e superiores e necessário alterar o arquivo **\_\_init__.py** de **frozendict** para apontar para a nova localização de **Mapping**.

Esse arquivo pode ser encontrado em:
```
LOCAL_DE_INSTALAÇÃO_DO_PYTHON\Lib\site-packages\frozendict
```
Na linha:
```python
class frozendict(collections.Mapping):
```

Mude **collections.Mapping** para **collections.abc.Mapping**.
```python
class frozendict(collections.abc.Mapping):
```

# Building

Primeiramente clone o repositório em uma pasta.
```cmd
git clone https://github.com/breno185dev/Sistema-Especialista.git
```
Depois rode o comando para criar a base de conhecimento.
```cmd
.\build -b
