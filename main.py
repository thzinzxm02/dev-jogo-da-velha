# Inicializa o tabuleiro
tabuleiro = [[" " for _ in range(3)] for _ in range(3)]

def mostra_tabuleiro(t):
    print("\n   0   1   2")
    for i in range(3):
        print(f"{i}  " + " | ".join(t[i]))
        if i < 2:
            print("  ---|---|---")

def verifica_vitoria(t, jogador):
    # Linhas e colunas
    for i in range(3):
        if all(t[i][j] == jogador for j in range(3)) or all(t[j][i] == jogador for j in range(3)):
            return True
    # Diagonais
    if all(t[i][i] == jogador for i in range(3)) or all(t[i][2 - i] == jogador for i in range(3)):
        return True
    return False

def verifica_empate(t):
    return all(t[i][j] != " " for i in range(3) for j in range(3))

def jogar():
    jogador_atual = "X"
    while True:
        mostra_tabuleiro(tabuleiro)
        print(f"\nVez do jogador {jogador_atual}")
        
        try:
            linha = int(input("Escolha a linha (0, 1 ou 2): "))
            coluna = int(input("Escolha a coluna (0, 1 ou 2): "))
        except ValueError:
            print("Digite apenas números inteiros!")
            continue

        if linha not in range(3) or coluna not in range(3):
            print("Posição inválida! Escolha entre 0 e 2.")
            continue

        if tabuleiro[linha][coluna] != " ":
            print("Essa posição já está ocupada!")
            continue

        tabuleiro[linha][coluna] = jogador_atual

        if verifica_vitoria(tabuleiro, jogador_atual):
            mostra_tabuleiro(tabuleiro)
            print(f"\nParabéns! O jogador {jogador_atual} venceu!")
            break

        if verifica_empate(tabuleiro):
            mostra_tabuleiro(tabuleiro)
            print("\nO jogo terminou em empate!")
            break

        jogador_atual = "O" if jogador_atual == "X" else "X"

if __name__ == "__main__":
    jogar()
