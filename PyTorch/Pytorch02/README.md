# Introdução ao PyTorch — Aprendendo uma Função Linear ($y = 2x + 3$)

Este projeto adapta e completa um trecho do notebook [Introdução_ao_Pytorch.ipynb](https://colab.research.google.com/github/pgdinamica/deeplearning/blob/main/notebooks/Introdu%C3%A7%C3%A3o_ao_Pytorch.ipynb) (do canal **Programação Dinâmica**) para execução local no **Antigravity** por meio do script [py02.py](py02.py).

O objetivo do código é construir e treinar a rede neural mais simples possível no PyTorch — um único neurônio linear — para descobrir os coeficientes de uma reta desconhecida $f(x) = 2x + 3$ apenas observando pares de entrada e saída $(x, f(x))$.

---

## O que foi corrigido em relação ao código original do Colab

Ao colar células do Google Colab em um arquivo `.py` local, alguns problemas impediam a execução ou deixavam o treinamento incompleto:

1. **Erro de indentação no `import` de `Dataset` e `DataLoader`**  
   A linha `from torch.utils.data import Dataset, DataLoader` estava indentada *dentro* do método `forward()` da classe `LineNetwork` (logo após o `return`), tornando-se código inalcançável e causando `NameError: name 'Dataset' is not defined`. Todos os imports foram movidos para o topo do arquivo.
2. **Erro de indentação na definição de `line`**  
   A linha `line = lambda x: 2*x + 3` estava indentada *dentro* do método `__getitem__()` da classe `AlgebraicDataset`, causando `NameError: name 'line' is not defined` na criação dos datasets.
3. **Ajuste de dimensão dos tensores (`unsqueeze(1)`)**  
   A camada `nn.Linear(1, 1)` espera tensores 2D no formato `(batch_size, 1)`, enquanto o `DataLoader` entrega tensores 1D `(batch_size,)` a partir das amostras escalares. O uso de `.unsqueeze(1)` ajusta o formato para `(batch_size, 1)` em `X` e `y`.
4. **Treinamento e avaliação completos**  
   O trecho original parava na definição do otimizador (`optimizer`). Foram adicionadas as funções `train()` e `test()`, o laço de épocas, a exibição da evolução da perda (*loss*), os parâmetros aprendidos (`weight` e `bias`) e exemplos de previsões.
5. **Organização e reprodutibilidade**  
   Remoção do import não utilizado (`numpy`), adição de `torch.manual_seed(42)` para resultados reproduzíveis e encapsulamento da execução em `main()` com `if __name__ == "__main__":`.

---

## Explicação detalhada do código (`py02.py`)

### 1. Importações
```python
import torch
from torch import nn
from torch.utils.data import Dataset, DataLoader
import torch.distributions.uniform as urand
```
- `torch`: núcleo do PyTorch (tensores, operações matemáticas, diferenciação automática e suporte à GPU).
- `nn`: módulos de redes neurais (`nn.Module`, `nn.Sequential`, `nn.Linear`, `nn.MSELoss`).
- `Dataset` e `DataLoader`: abstrações do PyTorch para organizar dados e carregá-los em lotes (*batches*) embaralhados.
- `urand`: distribuição uniforme para sortear valores aleatórios de $x$ dentro de um intervalo.

### 2. Definição do modelo (`LineNetwork`)
```python
class LineNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(1, 1)
        )

    def forward(self, x):
        return self.layers(x)
```
- Toda rede neural no PyTorch herda de `nn.Module`.
- `nn.Linear(1, 1)` cria uma camada linear com **1 entrada** e **1 saída**, implementando a equação:
  $$\hat{y} = w \cdot x + b$$
  onde $w$ (`weight`, peso) e $b$ (`bias`, viés) são os dois parâmetros treináveis inicializados aleatoriamente.
- `forward(self, x)` define como o dado de entrada `x` atravessa a rede para gerar a previsão.

### 3. Dataset personalizado (`AlgebraicDataset`)
```python
class AlgebraicDataset(Dataset):
    def __init__(self, f, interval, nsamples):
        X = urand.Uniform(interval[0], interval[1]).sample([nsamples])
        self.data = [(x, f(x)) for x in X]

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx]
```
- Herda de `torch.utils.data.Dataset` e implementa os três métodos esperados pelo PyTorch:
  - `__init__`: sorteia `nsamples` números reais uniformemente distribuídos no intervalo `(-10, 10)` e cria pares `(x, f(x))`.
  - `__len__`: informa quantas amostras existem no dataset.
  - `__getitem__`: devolve o par `(x, y)` no índice `idx`.

### 4. Preparação dos dados e `DataLoader`
```python
line = lambda x: 2 * x + 3
interval = (-10, 10)
train_nsamples = 1000
test_nsamples = 100

train_dataset = AlgebraicDataset(line, interval, train_nsamples)
test_dataset = AlgebraicDataset(line, interval, test_nsamples)

train_dataloader = DataLoader(train_dataset, batch_size=train_nsamples, shuffle=True)
test_dataloader = DataLoader(test_dataset, batch_size=test_nsamples, shuffle=True)
```
- Cria **1000 amostras para treino** e **100 amostras independentes para teste** (validação de generalização).
- O `DataLoader` agrupa os exemplos em lotes (*batches*) e embaralha a ordem (`shuffle=True`) a cada época.

### 5. Dispositivo, função de perda e otimizador
```python
device = "cuda" if torch.cuda.is_available() else "cpu"
model = LineNetwork().to(device)
lossfunc = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=1e-3)
```
- `device`: detecta automaticamente se há uma GPU NVIDIA compatível com CUDA disponível; caso contrário, executa na CPU.
- `model.to(device)`: move os parâmetros da rede para o dispositivo escolhido.
- `nn.MSELoss()`: **Erro Quadrático Médio** (*Mean Squared Error*), ideal para problemas de regressão:
  $$\text{MSE} = \frac{1}{N}\sum_{i=1}^{N}(\hat{y}_i - y_i)^2$$
- `torch.optim.SGD(..., lr=1e-3)`: **Gradiente Descendente Estocástico**, que ajusta `w` e `b` na direção oposta ao gradiente do erro, com passo controlado pela taxa de aprendizado (`lr = 0.001`).

### 6. Função de treinamento (`train`)
```python
def train(model, dataloader, lossfunc, optimizer, device):
    model.train()
    cumloss = 0.0

    for X, y in dataloader:
        X = X.unsqueeze(1).float().to(device)
        y = y.unsqueeze(1).float().to(device)

        pred = model(X)
        loss = lossfunc(pred, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        cumloss += loss.item()

    return cumloss / len(dataloader)
```
A cada lote, o ciclo clássico de treinamento do PyTorch executa 5 passos:
1. **Preparar os tensores** (`unsqueeze(1)`, `.float()`, `.to(device)`).
2. **Forward pass** (`pred = model(X)`): calcula a previsão atual.
3. **Cálculo da perda** (`loss = lossfunc(pred, y)`): mede o quão distante a previsão está do valor real.
4. **Backpropagation** (`optimizer.zero_grad()` seguido de `loss.backward()`): limpa gradientes antigos e calcula as derivadas parciais da perda em relação a `w` e `b`.
5. **Atualização dos pesos** (`optimizer.step()`): dá um passo de atualização nos parâmetros do modelo.

### 7. Função de avaliação (`test`)
```python
def test(model, dataloader, lossfunc, device):
    model.eval()
    cumloss = 0.0

    with torch.no_grad():
        for X, y in dataloader:
            X = X.unsqueeze(1).float().to(device)
            y = y.unsqueeze(1).float().to(device)

            pred = model(X)
            loss = lossfunc(pred, y)
            cumloss += loss.item()

    return cumloss / len(dataloader)
```
- `model.eval()`: coloca a rede em modo de avaliação.
- `with torch.no_grad()`: desativa o cálculo de gradientes, economizando memória e tempo, já que no teste não atualizamos pesos.

### 8. Laço de épocas e inspeção do resultado
Durante **2500 épocas**, a rede chama `train()` repetidamente e, a cada 500 épocas, imprime a perda de treino e teste. Ao final, o script exibe os valores aprendidos de `weight` e `bias` (que convergem para `2.0` e `3.0`) e testa previsões para valores específicos de `x`.

---

## Como executar no Antigravity

No terminal integrado do Antigravity (dentro da pasta do projeto), execute:

```powershell
python py02.py
```

### Exemplo de saída obtida

```text
Rodando na cuda
Época    1/2500 | Train Loss: 244.051987 | Test Loss: 201.488693
Época  500/2500 | Train Loss: 0.809418 | Test Loss: 0.806180
Época 1000/2500 | Train Loss: 0.109826 | Test Loss: 0.109386
Época 1500/2500 | Train Loss: 0.014902 | Test Loss: 0.014842
Época 2000/2500 | Train Loss: 0.002022 | Test Loss: 0.002014
Época 2500/2500 | Train Loss: 0.000274 | Test Loss: 0.000273

--- Resultado do Treinamento ---
Função real:      f(x) = 2.0000*x + 3.0000
Função aprendida: f(x) = 1.9999*x + 2.9835

--- Exemplos de Previsões ---
x =  -5.0 | Esperado:  -7.00 | Previsto:  -7.02
x =   0.0 | Esperado:   3.00 | Previsto:   2.98
x =   4.0 | Esperado:  11.00 | Previsto:  10.98
x =  10.0 | Esperado:  23.00 | Previsto:  22.98
```

Observe como a rede partiu de um erro médio quadrático alto (`244.05`) e, sem conhecer a fórmula original, convergiu para $w \approx 2{,}00$ e $b \approx 2{,}98$, acertando as previsões com ótima precisão.
