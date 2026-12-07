
'''O objetivo deste programa é que:
1. O usuário informe quatro números inteiros.
2. O programa deve calcular o quadrado de cada um desses números.
3. O programa deve verificar se o quadrado do terceiro número é superior ou igual a 1000.
    4. Se o quadrado do terceiro número for superior ou igual a 1000, o programa deve exibir apenas o quadrado do terceiro número.
    5. Se o quadrado do terceiro número for inferior a 1000, o programa deve exibir os quatro números informados e os seus respectivos quadrados.'''


numero1 = int(input("Digite o primeiro número: "))      #usuário informa o primeiro número inteiro
numero2 = int(input("Digite o segundo número: "))       #usuário informa o segundo número inteiro
numero3 = int(input("Digite o terceiro número: "))      #usuário informa o terceiro número inteiro
numero4 = int(input("Digite o quarto número: "))        #usuário informa o quarto número inteiro
quadrado1 = numero1 ** 2        #calcular o quadrado do primeiro número
quadrado2 = numero2 ** 2        #calcular o quadrado do segundo número
quadrado3 = numero3 ** 2        #calcular o quadrado do terceiro número
quadrado4 = numero4 ** 2        #calcular o quadrado do quarto número

#verificar se o quadrado do terceiro número é superior ou igual a 1000
if quadrado3 >= 1000:       #se o quadrado do terceiro número for superior ou igual a 1000, exibir apenas o quadrado do terceiro número
    print ("\nO quadrado do terceiro número é: %d." %quadrado3)         #exibir apenas o quadrado do terceiro número


else:       #se o quadrado do terceiro número for inferior a 1000, exibir os quatro números informados e os seus respectivos quadrados
    print ("O número um é: %d. O seu quadrado é: %d.\n\nO número dois é: %d. O seu quadrado é: %d.\n\nO número três é: %d. O seu quadrado é: %d.\n\nO número quatro é: %d. Seu quadrado é: %d." %(numero1, quadrado1, numero2, quadrado2, numero3, quadrado3, numero4, quadrado4))      #exibir os quatro números informados e os seus respectivos quadrados