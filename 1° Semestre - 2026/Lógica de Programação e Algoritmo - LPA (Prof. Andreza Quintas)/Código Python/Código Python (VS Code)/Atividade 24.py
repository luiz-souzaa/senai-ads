
'''O objetivo deste programa é que:
1. O usuário informe o peso do peixe que ele pescou.
2. O programa deve verificar se o peso do peixe é superior a 50 kg.
    3. Se o peso do peixe for superior a 50 kg, o programa deve calcular o excesso de peso e a multa a ser paga, considerando que a multa é de R$ 4,00 por kg de excesso.
    4. Se o peso do peixe for igual ou inferior a 50 kg, o programa deve concluir que não há excesso de peso e que não há multa a ser paga.
5. O programa deve exibir o peso do peixe, o excesso de peso (se houver, se não, deve ser exibido como zero) e a multa a ser paga (se houver, se não, deve ser exibido como zero).'''


peso = float(input("Qual o peso do peixe? ")) #usuário informa o peso do peixe

#verificar se o peso do peixe é superior a 50 kg
if peso > 50:       #se o peso do peixe for superior a 50 kg, calcular o excesso de peso e a multa a ser paga
    excesso = peso - 50
    multa = excesso * 4


else:       #se o peso do peixe for igual ou inferior a 50 kg, concluir que não há excesso de peso e que não há multa a ser paga
    excesso = 0
    multa = 0


print("O peso do peixe é:", peso, " kg.\n O excesso é:", excesso, " kg.\n A multa é: R$ ", multa, ".")      #exibir o peso do peixe, o excesso de peso (se houver) e a multa a ser paga (se houver)