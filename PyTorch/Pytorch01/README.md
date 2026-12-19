# Perceptron — Neurônio Artificial em Python (Introdução ao PyTorch)

Este projeto contém uma adaptação executável em ambiente local (**Antigravity**) do trecho de código da **Seção 1.1 — O "neurônio artificial"** do notebook [Introdução ao PyTorch | Primeiros passos com Deep Learning](https://colab.research.google.com/github/pgdinamica/deeplearning/blob/main/notebooks/Introdu%C3%A7%C3%A3o_ao_Pytorch.ipynb) do canal **Programação Dinâmica** (baseado na implementação de *Thomas Countz*).

---

## Estrutura do Projeto

```text
Pytorch01/
├── py01/
│   └── py01.py   # Implementação da classe Perceptron e exemplos executáveis
└── README.md     # Explicação detalhada do código e instruções de uso
```

---

## O que foi ajustado para executar no Antigravity

O código original copiado da célula do Google Colab apenas definia a classe `Perceptron`, sem executá-la, e dependia do `numpy` (que já vem pré-instalado no Colab, mas não estava instalado no ambiente Python local). Os ajustes realizados foram:

1. **Instalação do `numpy`**: instalado via `pip install numpy` no ambiente Python local para resolver o erro `ModuleNotFoundError: No module named 'numpy'`.
2. **Padronização para Python 3 e PEP 8**: alterado `class Perceptron(object):` para `class Perceptron:` e padronizada a indentação para 4 espaços.
3. **Flexibilidade e validação de parâmetros**:
   - Adicionado o parâmetro opcional `weights=None` no método `__init__`, mantendo compatibilidade total com `Perceptron(no_of_inputs)` (que continua inicializando com zeros).
   - Adicionada validação de formato (`shape`) para `weights` e `inputs`, evitando erros confusos caso a quantidade de valores seja incompatível.
   - Conversão da saída para `float` nativo do Python para uma exibição limpa no terminal.
4. **Bloco de execução (`if __name__ == "__main__":`)**: adicionado ao final do arquivo para demonstrar o comportamento do neurônio tanto com pesos zerados (padrão do Colab) quanto com pesos e *bias* configurados.

---

## Explicação do Código (`py01/py01.py`)

### 1. Importação da biblioteca

```python
import numpy as np
```

O **NumPy** é usado para armazenar o vetor de pesos e calcular o produto escalar (*dot product*) de forma eficiente através de `np.dot`.

---

### 2. Construtor `__init__`: entradas, pesos e *bias*

```python
class Perceptron:
    def __init__(self, no_of_inputs, weights=None):
        self.no_of_inputs = no_of_inputs
        if weights is None:
            self.weights = np.zeros(no_of_inputs + 1, dtype=float)
        else:
            ...
```

- `no_of_inputs`: define quantas entradas ($x_1, x_2, \dots, x_n$) o neurônio recebe.
- `no_of_inputs + 1`: o vetor `self.weights` tem **uma posição extra** para armazenar o **viés (*bias*)**:
  - `self.weights[0]` → **bias** ($b$), um deslocamento somado ao resultado independentemente das entradas;
  - `self.weights[1:]` → **pesos sinápticos** ($w_1, w_2, \dots, w_n$), que definem a importância de cada entrada.
- Quando `weights` não é informado, todos os valores iniciam em `0.0` (`np.zeros`).

---

### 3. Método `predict`: soma ponderada e função de ativação

```python
def predict(self, inputs):
    inputs_array = np.asarray(inputs, dtype=float)
    ...
    summation = float(np.dot(inputs_array, self.weights[1:]) + self.weights[0])
    if summation > 0:
        activation = summation
    else:
        activation = 0.0
    return activation
```

O cálculo acontece em duas etapas fundamentais de qualquer neurônio artificial:

#### Etapa A — Soma Ponderada (Combinação Linear)

$$z = \sum_{i=1}^{n} (x_i \cdot w_i) + b = \mathbf{x} \cdot \mathbf{w} + b$$

No código, `np.dot(inputs_array, self.weights[1:])` multiplica cada entrada pelo seu respectivo peso e soma tudo; em seguida, soma-se `self.weights[0]` (o *bias*).

#### Etapa B — Função de Ativação (ReLU)

$$f(z) = \max(0, z) = \begin{cases} z, & \text{se } z > 0 \\ 0, & \text{se } z \le 0 \end{cases}$$

- Se o resultado `summation` for **positivo**, o neurônio "dispara" e retorna o próprio valor `summation`.
- Se for **zero ou negativo**, o neurônio bloqueia o sinal e retorna `0.0`.

> **Nota pedagógica:** No Perceptron clássico original (função degrau), a ativação retornava apenas `1` ou `0`. Neste trecho do notebook do Programação Dinâmica, a ativação foi escrita como **ReLU** (*Rectified Linear Unit*), que é a função de ativação mais utilizada em redes neurais profundas e no próprio PyTorch (`torch.nn.ReLU`).

---

### 4. Por que este código ainda não "aprende"?

Esta classe implementa apenas a etapa de **inferência / passagem direta (*forward pass*)**: ela recebe entradas, aplica pesos fixos e devolve uma saída.

Se os pesos permanecerem zerados (`np.zeros`), `summation` será sempre `0.0` e a saída será sempre `0.0`. Para que um neurônio ou rede neural aprenda automaticamente os melhores pesos, é necessário:
1. Uma **função de perda (*loss function*)** para medir o erro (ex.: `nn.MSELoss` no PyTorch);
2. Um **otimizador** para ajustar os pesos na direção que reduz o erro (ex.: `torch.optim.SGD`).

É exatamente essa evolução que o restante do notebook apresenta ao migrar do Perceptron em NumPy para redes neurais em **PyTorch**.

---

## Como Executar no Antigravity

### Pré-requisitos
- Python 3 instalado
- NumPy instalado:
  ```powershell
  pip install numpy
  ```

### Executando o script

A partir da pasta raiz do projeto (`Pytorch01`), execute no terminal:

```powershell
python py01\py01.py
```

### Saída esperada

```text
=== 1. Perceptron com pesos zerados (padrão do Colab) ===
Pesos [bias, w1, w2]: [0. 0. 0.]
Entrada: [2. 3.] -> Saída: 0.0

=== 2. Perceptron com bias e pesos definidos ===
Pesos [bias, w1, w2]: [-1.   0.8  0.6]
Entrada: [2.0, 3.0] -> Saída: 2.40
Entrada: [1.0, 0.5] -> Saída: 0.10
Entrada: [0.5, 0.5] -> Saída: 0.00
Entrada: [-2.0, 1.0] -> Saída: 0.00
```

#### Conferência dos cálculos do exemplo 2 (`bias = -1.0`, `w1 = 0.8`, `w2 = 0.6`):
- `[2.0, 3.0]` → $(0.8 \times 2.0) + (0.6 \times 3.0) - 1.0 = 2.4 > 0 \Rightarrow \mathbf{2.40}$
- `[1.0, 0.5]` → $(0.8 \times 1.0) + (0.6 \times 0.5) - 1.0 = 0.1 > 0 \Rightarrow \mathbf{0.10}$
- `[0.5, 0.5]` → $(0.8 \times 0.5) + (0.6 \times 0.5) - 1.0 = -0.3 \le 0 \Rightarrow \mathbf{0.00}$
- `[-2.0, 1.0]` → $(0.8 \times -2.0) + (0.6 \times 1.0) - 1.0 = -2.0 \le 0 \Rightarrow \mathbf{0.00}$
