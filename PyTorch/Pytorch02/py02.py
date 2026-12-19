import torch
from torch import nn
from torch.utils.data import Dataset, DataLoader
import torch.distributions.uniform as urand


class LineNetwork(nn.Module):
    # Inicialização da arquitetura da rede
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(1, 1)
        )

    # Como a rede computa a saída (forward pass)
    def forward(self, x):
        return self.layers(x)


class AlgebraicDataset(Dataset):
    def __init__(self, f, interval, nsamples):
        X = urand.Uniform(interval[0], interval[1]).sample([nsamples])
        self.data = [(x, f(x)) for x in X]

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx]


def train(model, dataloader, lossfunc, optimizer, device):
    model.train()
    cumloss = 0.0

    for X, y in dataloader:
        # Ajusta formato de (batch_size,) para (batch_size, 1) exigido por nn.Linear(1, 1)
        X = X.unsqueeze(1).float().to(device)
        y = y.unsqueeze(1).float().to(device)

        pred = model(X)
        loss = lossfunc(pred, y)

        # Zera os gradientes acumulados antes do backpropagation
        optimizer.zero_grad()
        # Calcula os gradientes
        loss.backward()
        # Atualiza os pesos (w e b)
        optimizer.step()

        cumloss += loss.item()

    return cumloss / len(dataloader)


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


def main():
    # Semente para reprodutibilidade dos resultados
    torch.manual_seed(42)

    # Função alvo que a rede deve aprender: f(x) = 2x + 3
    line = lambda x: 2 * x + 3
    interval = (-10, 10)
    train_nsamples = 1000
    test_nsamples = 100

    train_dataset = AlgebraicDataset(line, interval, train_nsamples)
    test_dataset = AlgebraicDataset(line, interval, test_nsamples)

    train_dataloader = DataLoader(train_dataset, batch_size=train_nsamples, shuffle=True)
    test_dataloader = DataLoader(test_dataset, batch_size=test_nsamples, shuffle=True)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Rodando na {device}")

    model = LineNetwork().to(device)

    # Função de perda (loss function): Erro quadrático médio (Mean Squared Error)
    lossfunc = nn.MSELoss()
    # Otimizador: Gradiente Descendente Estocástico (Stochastic Gradient Descent)
    # lr = taxa de aprendizado (learning rate)
    optimizer = torch.optim.SGD(model.parameters(), lr=1e-3)

    epochs = 2500
    for t in range(epochs):
        train_loss = train(model, train_dataloader, lossfunc, optimizer, device)
        if t == 0 or (t + 1) % 500 == 0:
            test_loss = test(model, test_dataloader, lossfunc, device)
            print(f"Época {t + 1:4d}/{epochs} | Train Loss: {train_loss:.6f} | Test Loss: {test_loss:.6f}")

    # Inspeciona os parâmetros aprendidos (peso w e viés b)
    linear_layer = model.layers[0]
    weight = linear_layer.weight.item()
    bias = linear_layer.bias.item()
    print("\n--- Resultado do Treinamento ---")
    print("Função real:      f(x) = 2.0000*x + 3.0000")
    print(f"Função aprendida: f(x) = {weight:.4f}*x + {bias:.4f}")

    # Testa algumas previsões pontuais
    print("\n--- Exemplos de Previsões ---")
    test_values = [-5.0, 0.0, 4.0, 10.0]
    model.eval()
    with torch.no_grad():
        for val in test_values:
            x_tensor = torch.tensor([[val]], device=device)
            y_pred = model(x_tensor).item()
            y_true = line(val)
            print(f"x = {val:5.1f} | Esperado: {y_true:6.2f} | Previsto: {y_pred:6.2f}")


if __name__ == "__main__":
    main()
