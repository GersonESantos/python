import numpy as np


class Perceptron:
    """Implementação simples de um neurônio artificial (Perceptron) com ativação ReLU.

    Baseado na seção 1.1 do notebook 'Introdução ao Pytorch' (Programação Dinâmica),
    adaptado da implementação de Thomas Countz.
    """

    def __init__(self, no_of_inputs, weights=None):
        self.no_of_inputs = no_of_inputs
        if weights is None:
            # weights[0] representa o viés (bias) e weights[1:] os pesos das entradas
            self.weights = np.zeros(no_of_inputs + 1, dtype=float)
        else:
            weights_array = np.asarray(weights, dtype=float)
            if weights_array.shape != (no_of_inputs + 1,):
                raise ValueError(
                    f"Esperados {no_of_inputs + 1} valores (1 bias + {no_of_inputs} pesos), "
                    f"recebido formato {weights_array.shape}."
                )
            self.weights = weights_array

    def predict(self, inputs):
        inputs_array = np.asarray(inputs, dtype=float)
        if inputs_array.shape != (self.no_of_inputs,):
            raise ValueError(
                f"Esperadas {self.no_of_inputs} entradas, recebido formato {inputs_array.shape}."
            )

        summation = float(np.dot(inputs_array, self.weights[1:]) + self.weights[0])
        if summation > 0:
            activation = summation
        else:
            activation = 0.0
        return activation


if __name__ == "__main__":
    print("=== 1. Perceptron com pesos zerados (padrão do Colab) ===")
    p_zerado = Perceptron(no_of_inputs=2)
    entrada_exemplo = np.array([2.0, 3.0])
    print(f"Pesos [bias, w1, w2]: {p_zerado.weights}")
    print(f"Entrada: {entrada_exemplo} -> Saída: {p_zerado.predict(entrada_exemplo)}")

    print("\n=== 2. Perceptron com bias e pesos definidos ===")
    # bias = -1.0, w1 = 0.8, w2 = 0.6
    # Fórmula: z = (0.8 * x1) + (0.6 * x2) + (-1.0), ativação ReLU: max(0, z)
    p_configurado = Perceptron(no_of_inputs=2, weights=[-1.0, 0.8, 0.6])
    print(f"Pesos [bias, w1, w2]: {p_configurado.weights}")

    entradas_teste = [
        [2.0, 3.0],   # z = 1.6 + 1.8 - 1.0 = 2.4 -> ativado (2.4)
        [1.0, 0.5],   # z = 0.8 + 0.3 - 1.0 = 0.1 -> ativado (0.1)
        [0.5, 0.5],   # z = 0.4 + 0.3 - 1.0 = -0.3 -> zerado pela ReLU (0.0)
        [-2.0, 1.0],  # z = -1.6 + 0.6 - 1.0 = -2.0 -> zerado pela ReLU (0.0)
    ]

    for entrada in entradas_teste:
        saida = p_configurado.predict(entrada)
        print(f"Entrada: {entrada} -> Saída: {saida:.2f}")
