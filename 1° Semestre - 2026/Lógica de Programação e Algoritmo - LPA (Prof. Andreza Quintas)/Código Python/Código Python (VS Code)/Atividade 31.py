
import time
print("\n\n         Olá! Seja bem vindo ao jogo da velha!\n\n")
tabuleiro = ["           __________________________",
             "          |                          |",
             "          |          |    |          |",
             "          |      ____|____|____      |",
             "          |          |    |          |",
             "          |      ____|____|____      |",
             "          |          |    |          |",
             "          |          |    |          |",
             "          |                          |",
             "          |__________________________|"
]

while True:
    for line in tabuleiro:
        print(line)
        time.sleep(0.5)
    
    decision = input("Você deseja continuar a gerar esse desenho? (s/n)\n-> ")   
    if decision.lower() == "n":
        print("\n\nEncerrando o programa...\n")
        break