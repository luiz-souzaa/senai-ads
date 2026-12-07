#NOME DOS ALUNOS: Daniel Enrico, João Lucas, Luiz Fernando, Victor Coura
'''O objetivo deste programa é que:
1. O usuário informe um número inteiro.
2. O programa deve verificar se o número informado é maior que 1.
    3. Se o número informado for maior que 1, o programa deve verificar se ele é primo ou não (ou seja, se ele é divisível apenas por 1 e por ele mesmo).
        4. Se o número for primo, o programa deve exibir uma mensagem informando que o número é primo.
        5. Se o número não for primo, o programa deve exibir uma mensagem informando que o número não é primo e indicar um divisor do número (além de 1 e do próprio número).
    6. Se o número informado for menor ou igual a 1, o programa deve exibir uma mensagem informando que números menores ou iguais a 1 não são considerados primos.'''

numero = int(input("Digite um número inteiro:\n-> "))       #usuário informa um número inteiro
i = 2      #criação da variável i para verificar os divisores do número informado, começando por 2 (o menor número primo)


if numero > 1:     #verificar se o número informado é maior que 1

    while i < numero:       #se o número informado for maior que 1, verificar se ele é primo ou não (ou seja, se ele é divisível apenas por 1 e por ele mesmo)
        valor = numero % i
        if valor == 0:
            print(f"O número {numero} não é primo, pois é divisível por {i}.")
            break
        i += 1
    else:       #se o número for primo, exibir uma mensagem informando que o número é primo
        print(f"O número {numero} é primo.")

else:       #se o número informado for menor ou igual a 1, exibir uma mensagem informando que números menores ou iguais a 1 não são considerados primos
    print("Números menores ou iguais a 1 não são considerados primos.")