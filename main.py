

import random

def jogar():
    print("********************************")
    print("*** Bem-vindo ao jogo da forca !***")
    print("********************************")
    
    # Definição da palavra secreta e estado inicial
    palavras = ["python", "programacao", "desenvolvedor", "algoritmo"]
    palavra_secreta = random.choice(palavras).upper()
    letras_acertadas = ["_" for letra in palavra_secreta]
    
    enforcou = False
    acertou = False
    erros = 0
    tentativas = 6 
    
    print(f"Palavra: {' '.join(letras_acertadas)}")
    
    while not enforcou and not acertou:
        chute = input("Qual letra? ").strip().upper()
        
        if chute in palavra_secreta:
            # Atualiza as letras acertadas
            for index, letra in enumerate(palavra_secreta):
                if chute == letra:
                    letras_acertadas[index] = letra
        else:
            erros += 1
            print(f"Ops, você errou! Faltam {tentativas - erros} tentativas.")
        
        # Verifica se o jogador enforcou ou acertou a palavra
        enforcou = erros == tentativas
        acertou = "_" not in letras_acertadas
        
        # Exibe o estado atual da palavra
        print(f"{' '.join(letras_acertadas)}")
                    
    # Mensagens de vitória ou derrota
    if acertou:
        print("Você ganhou!")
    else:
        print(f"Você perdeu! A palavra era {palavra_secreta}.")

# Chama a função jogar se o script for executado diretamente
if __name__ == "__main__":
    jogar()