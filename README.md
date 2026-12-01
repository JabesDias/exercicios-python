# 🐍 Guia de Referência Rápida em Python

Este repositório reúne as principais funções, métodos e estruturas básicas de **Python** utilizados nos nossos exercícios até agora.

---

## 📥 Entrada e Saída de Dados

| Função | Descrição | Exemplo |
| :--- | :--- | :--- |
| `print()` | Exibe mensagens ou valores no terminal. | `print("Olá, mundo!")` |
| `input()` | Lê uma entrada do usuário pelo teclado (sempre retorna `str`). | `nome = input("Seu nome: ")` |
| `input().split()` | Lê vários valores na mesma linha separados por espaço e os divide em uma lista. | `a, b, c = input().split()` |

---

## 🔄 Conversão de Tipos (Casting)

| Função | Descrição | Exemplo |
| :--- | :--- | :--- |
| `int()` | Converte um valor para número inteiro. | `idade = int(input("Idade: "))` |
| `float()` | Converte um valor para número decimal (ponto flutuante). | `raio = float(input("Raio: "))` |
| `str()` | Converte um valor para texto (string). | `texto = str(123)` |
| `bool()` | Converte um valor para booleano (`True` ou `False`). | `ativo = bool(1)` |
| `type()` | Retorna o tipo de dado de uma variável ou valor. | `print(type(10.5))` |

---
