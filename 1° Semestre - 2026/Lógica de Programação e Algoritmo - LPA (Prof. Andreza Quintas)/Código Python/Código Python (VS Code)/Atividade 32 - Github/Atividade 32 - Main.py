import ativ32tabuleiros
import os
import time


print("\n\n         Olá! Seja bem vindo ao jogo da velha!\n\n")

for line in ativ32tabuleiros.tabuleiroVoid:
    print(line)
    time.sleep(0.5)

symbol = input("O tabuleiro está vazio. Ele possui 9 espaços, que são organizados em 3 linhas e 3 colunas.\nVocê deseja adicionar um X ou O?\n-> ")
line = int(input(f"\n\nEm qual linha você deseja colocar o {symbol.capitalize()}? (1, 2 ou 3)\n-> "))
column = int(input(f"\n\nEm qual coluna você deseja colocar o {symbol.capitalize()}? (1, 2 ou 3)\n-> "))

if line == 1 and column == 1 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop11x:
        print(line)
        time.sleep(0.5)
elif line == 1 and column == 2 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop12x:
        print(line)
        time.sleep(0.5)
elif line == 1 and column == 3 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop13x:
        print(line)
        time.sleep(0.5)
elif line == 2 and column == 1 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop21x:
        print(line)
        time.sleep(0.5)
elif line == 2 and column == 2 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop22x:
        print(line)
        time.sleep(0.5)
elif line == 2 and column == 3 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop23x:
        print(line)
        time.sleep(0.5)
elif line == 3 and column == 1 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop31x:
        print(line)
        time.sleep(0.5)
elif line == 3 and column == 2 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop32x:
        print(line)
        time.sleep(0.5)
elif line == 3 and column == 3 and symbol.lower() == "x":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop33x:
        print(line)
        time.sleep(0.5)
elif line == 1 and column == 1 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop11o:
        print(line)
        time.sleep(0.5)
elif line == 1 and column == 2 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop12o:
        print(line)
        time.sleep(0.5)
elif line == 1 and column == 3 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop13o:
        print(line)
        time.sleep(0.5)
elif line == 2 and column == 1 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop21o:
        print(line)
        time.sleep(0.5)
elif line == 2 and column == 2 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop22o:
        print(line)
        time.sleep(0.5)
elif line == 2 and column == 3 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop23o:
        print(line)
        time.sleep(0.5)
elif line == 3 and column == 1 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop31o:
        print(line)
        time.sleep(0.5)
elif line == 3 and column == 2 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop32o:
        print(line)
        time.sleep(0.5)
elif line == 3 and column == 3 and symbol.lower() == "o":
    os.system("cls" if os.name == "nt" else "clear")
    for line in ativ32tabuleiros.tabuleirop33o:
        print(line)
        time.sleep(0.5)
else:
    os.system("cls" if os.name == "nt" else "clear")
    print("\n\nOpção inválida. Por favor, certifique-se de inserir um símbolo válido (X ou O) e uma linha e coluna entre 1 e 3.\n")

print("\n\nPrograma realizado com sucesso!\n")