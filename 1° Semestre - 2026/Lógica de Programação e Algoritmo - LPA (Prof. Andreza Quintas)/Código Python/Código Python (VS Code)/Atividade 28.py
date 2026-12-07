
'''O objetivo deste programa é que:
1. O usuário informe o valor da base do retângulo.
2. O usuário informe o valor da altura do retângulo.
3. O programa deve calcular a área do retângulo.
4. O programa deve exibir a área do retângulo.'''

base = (int(input("Digite o valor da base do retângulo:\n-> ")))        #usuário informa o valor da base do retângulo
altura = (int(input("Digite o valor da altura do retângulo:\n-> ")))        #usuário informa o valor da altura do retângulo
area = base * altura        #calcular a área do retângulo
print("A base do retangulo é: %d.\nA altura do retangulo é: %d.\n\nPara calcular a área do retângulo, basta multiplicar a base (%d), pela altura (%d).\n\nA área do retângulo é: %d." %(base, altura, base, altura, area))      #exibir a área do retângulo