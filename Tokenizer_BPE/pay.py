import re
from collections import Counter

# 1. Corpus de exemplo (palavra -> frequência)
# O marcador </w> indica o fim de uma palavra (ajuda o modelo a diferenciar
# sufixos de prefixos, ex: "er" no fim de "player" vs no início de "erro").
vocabulario_treino = {
    "h u g </w>": 10,
    "p u g </w>": 5,
    "p u n </w>": 12,
    "b u n </w>": 4,
    "h u g s </w>": 5,
}


def contar_pares(vocab: dict[str, int]) -> Counter:
    """Conta a frequência de cada par de símbolos adjacentes no vocabulário."""
    pares = Counter()
    for palavra, freq in vocab.items():
        simbolos = palavra.split()
        for i in range(len(simbolos) - 1):
            pares[(simbolos[i], simbolos[i + 1])] += freq
    return pares


def fundir_par(par: tuple[str, str], vocab: dict[str, int]) -> dict[str, int]:
    """Substitui todas as ocorrências do par vencedor pelo símbolo fundido."""
    novo_vocab = {}
    # Escapa caracteres especiais para usar na expressão regular
    bigram = re.escape(" ".join(par))
    # Garante que o par seja substituído apenas quando estiver isolado por espaços
    padrao = re.compile(r"(?<!\S)" + bigram + r"(?!\S)")
    substituto = "".join(par)

    for palavra, freq in vocab.items():
        nova_palavra = padrao.sub(substituto, palavra)
        novo_vocab[nova_palavra] = freq

    return novo_vocab


# --- FASE 1: TREINAMENTO ---
num_fusoes = 6
regras_fusao = []  # Guarda a ordem exata das fusões aprendidas

print("--- INICIANDO TREINAMENTO BPE ---")
for i in range(num_fusoes):
    pares = contar_pares(vocabulario_treino)
    if not pares:
        break

    # Pega o par com maior contagem
    melhor_par = max(pares, key=pares.get)
    vocabulario_treino = fundir_par(melhor_par, vocabulario_treino)
    regras_fusao.append(melhor_par)

    print(
        f"Iteração {i + 1}: fundiu {melhor_par} -> '{''.join(melhor_par)}' (freq: {pares[melhor_par]})"
    )

print("\nVocabulário final após fusões:")
for palavra in vocabulario_treino:
    print(" ", palavra)


# --- FASE 2: TOKENIZAR UMA PALAVRA NOVA ---
def tokenizar(palavra: str, regras: list[tuple[str, str]]) -> list[str]:
    """Aplica as regras aprendidas na ordem exata em que foram criadas."""
    tokens = list(palavra) + ["</w>"]

    for par in regras:
        i = 0
        while i < len(tokens) - 1:
            if (tokens[i], tokens[i + 1]) == par:
                tokens[i : i + 2] = ["".join(par)]  # Funde os dois tokens
            else:
                i += 1

    return tokens


print("\n--- TESTANDO EM PALAVRAS NOVAS ---")
print("Palavra 'bug':", tokenizar("bug", regras_fusao))
print("Palavra 'pugs':", tokenizar("pugs", regras_fusao))